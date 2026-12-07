#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""publish.py —— 把「每日复盘」最新方法同步到开源仓库，并登记一条更新日志。

规则（硬性）：
  1. 「为什么改」必须由维护者本人口述，--reason 必填；脚本不做任何润色。
  2. 发布前做**脱敏闸门**：扫描待同步文件里的本地路径 / 表单 ID / 令牌 / 密钥。
     命中任意一条 → 中止，不推。
  3. 同步的只是「干净可开源」的子集：docs 方法论 + scripts 通用参考，绝不带 SKILL.md 全文
     （那里面是个人化的流程与数据）。

用法：
  python tools/publish.py --reason "用户本人的原话" [--skill-dir <你的 skill 目录>] [--dry-run]
"""
import argparse, os, re, shutil, subprocess, sys, urllib.request, json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent          # open_repo/
DEFAULT_SKILL = Path.home() / '.workbuddy' / 'skills' / 'feishu-daily-review'

# 只同步这些干净文件（相对 skill 目录 → 相对 repo 目录）
SYNC = {
    'references/four-thinking-guide.md': 'docs/four-thinking-guide.md',
    'references/source-text-four-thinking.md': 'docs/source-text-four-thinking.md',
    'references/source-text-review-chapter.md': 'docs/source-text-review-chapter.md',
}

# 脱敏闸门：命中即中止
PATTERNS = [
    ('本地绝对路径', re.compile(r'[A-Za-z]:[\\/]Users[\\/]')),
    ('飞书表单ID', re.compile(r'tbl[A-Za-z0-9]{12,}')),
    ('飞书 base token', re.compile(r'[A-Za-z0-9]{20,}(?=.*bitable)')),
    ('API 密钥', re.compile(r'(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|cfut_[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9]{20,})')),
    ('邮箱/手机号', re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|1[3-9]\d{9}')),
]

def scan(path):
    hits = []
    try:
        txt = Path(path).read_text(encoding='utf-8', errors='replace')
    except Exception:
        return hits
    for label, rx in PATTERNS:
        for m in rx.finditer(txt):
            hits.append((label, m.group(0)[:40]))
            break
    return hits

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--reason', required=True, help='本次更新的『为什么』，维护者本人的原话')
    ap.add_argument('--skill-dir', default=str(DEFAULT_SKILL))
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    skill = Path(args.skill_dir)
    if not skill.exists():
        sys.exit(f'找不到 skill 目录：{skill}')

    # 1) 脱敏闸门
    blocked = []
    for src_rel in SYNC:
        src = skill / src_rel
        if not src.exists():
            print(f'  跳过（源文件不存在）：{src_rel}')
            continue
        hits = scan(src)
        if hits:
            blocked.append((src_rel, hits))
    if blocked:
        print('🛑 脱敏检查未通过，已中止：')
        for f, hs in blocked:
            print(f'  {f}:')
            for label, sample in hs:
                print(f'    - {label}: {sample}…')
        sys.exit(1)
    print('✓ 脱敏检查通过（无本地路径 / 表单 ID / 令牌 / 邮箱手机号）')

    # 2) 同步文件
    changed = []
    for src_rel, dst_rel in SYNC.items():
        src = skill / src_rel
        if not src.exists():
            continue
        dst = REPO / dst_rel
        if dst.exists() and dst.read_bytes() == src.read_bytes():
            continue
        if not args.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        changed.append(dst_rel)
        print(f'  {"(dry) " if args.dry_run else ""}同步 {src_rel} → {dst_rel}')

    if not changed:
        print('没有内容变化，跳过提交。')
        return

    # 3) 追加更新日志（理由用原话，不润色）
    from datetime import date
    entry = f"\n## {date.today().isoformat()}\n\n**改了**：{', '.join(changed)}\n\n**为什么**：{args.reason}\n"
    if not args.dry_run:
        with open(REPO / 'CHANGELOG.md', 'a', encoding='utf-8') as f:
            f.write(entry)
    print(f'  {"(dry) " if args.dry_run else ""}追加更新日志：{args.reason}')

    if args.dry_run:
        print('DRY-RUN 完成，未提交。')
        return

    # 4) 提交并推送
    subprocess.run(['git', 'add', '-A'], cwd=REPO, check=True)
    subprocess.run(['git', 'commit', '-q', '-m', f'update: {args.reason[:60]}'], cwd=REPO, check=True)
    subprocess.run(['git', 'push', 'origin', 'main'], cwd=REPO, check=True)
    print('✓ 已推送，GitHub Pages 会自动更新。')

if __name__ == '__main__':
    main()
