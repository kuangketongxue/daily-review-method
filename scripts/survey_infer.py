#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""survey_infer.py —— 每日复盘「数据预填」推断引擎（参考实现）

理念：
  能从记录里查到的事实，不要问用户。
  - 睡眠记录显示晚起 → 「5:30 起床」自动判没做到、早间任务自动归因「起床晚」
  - 健身/阅读当日未打卡 → 运动/阅读任务自动归因
  - 数据无法判断的（卷子为什么没做完、那个时段在想什么）→ 留空，交给本人

本文件是**纯函数库**：你负责从自己的数据源取出当日事实，传进来；
它只负责把事实映射成「预填建议」。不读取任何私有接口、不含任何个人配置。

输入均为可选：缺哪项，就少推哪一类（绝不硬编一个假原因）。

用法示例：
    from survey_infer import infer
    result = infer(
        date="2026-12-08",
        wake_at="10:20",             # 当日起床时间，如无则 None
        wake_goal="05:30",
        unfinished_tasks=[           # [(任务名, 所属时间块), ...]
            ("英语卷", "5:30-7:00 早随"),
            ("跑步5公里", "16:30-18:00 运动2"),
        ],
        fitness_done=False,          # 当日健身打卡
        reading_done=False,          # 当日阅读打卡
        all_task_count=12,           # 当日任务总数（用于「全部完成」原则）
        unfinished_count=4,
    )
    # result["cause_by_task"]      -> {任务名: "推断原因（带来源标记）"}
    # result["principle_by_name"]  -> {原则名: {"state": "没做到"/"部分做到", "why": "..."}}
"""

MARK = "【推断·%s】"
MORNING_KEYS = ("早随", "早读", "晨读", "早上")
FIT_KEYS = ("跑", "运动", "健身")
READ_KEYS = ("阅读", "读书")


def _to_min(hhmm):
    if not hhmm or ":" not in str(hhmm):
        return None
    try:
        h, m = str(hhmm).split(":")[:2]
        return int(h) * 60 + int(m)
    except ValueError:
        return None


def infer(date, wake_at=None, wake_goal="05:30", wake_late_threshold="07:30",
          unfinished_tasks=None, fitness_done=None, reading_done=None,
          all_task_count=None, unfinished_count=None):
    """返回 {cause_by_task, principle_by_name, meta}。所有参数可选。"""
    cause = {}
    principles = {}
    unfinished_tasks = unfinished_tasks or []

    wake_min = _to_min(wake_at)
    late_min = _to_min(wake_late_threshold) or (7 * 60 + 30)
    goal_min = _to_min(wake_goal) or (5 * 60 + 30)
    late = wake_min is not None and wake_min >= late_min
    wake_txt = wake_at or ""

    # ── 任务归因：只用任务名判定（块名会跨类串味，实测踩过）──
    for name, block in unfinished_tasks:
        name = str(name or "")
        reason = ""
        if late and any(k in name for k in MORNING_KEYS):
            reason = f"今早 {wake_txt} 起床，早上时段被压缩 " + (MARK % "作息记录")
        elif reading_done is False and any(k in name for k in READ_KEYS):
            reason = "每日阅读当日未打卡 " + (MARK % "阅读记录")
        elif fitness_done is False and any(k in name for k in FIT_KEYS):
            reason = "每日健身当日未打卡 " + (MARK % "健身记录")
        # 其余（试卷、专项等）→ 数据推不出，留空
        if reason:
            cause[name] = reason

    # ── 原则判定：只判可查证的 ──
    if late and wake_min is not None and wake_min > goal_min:
        principles["按目标时间起床"] = {"state": "没做到",
                                     "why": f"今早 {wake_txt} 起床，晚于 {wake_goal} " + (MARK % "作息记录")}
    if fitness_done is False:
        principles["每日运动"] = {"state": "没做到", "why": "当日未打卡 " + (MARK % "健身记录")}
    if reading_done is False:
        principles["每日阅读"] = {"state": "没做到", "why": "当日未打卡 " + (MARK % "阅读记录")}
    if all_task_count and unfinished_count is not None and all_task_count > 0:
        if unfinished_count == 0:
            pass
        else:
            principles["当天任务全部完成"] = {"state": "部分做到",
                                         "why": f"当日 {unfinished_count}/{all_task_count} 项未完成 " + (MARK % "任务记录")}

    return {
        "cause_by_task": cause,
        "principle_by_name": principles,
        "meta": {
            "date": date,
            "late_wake": late,
            "has_sleep": wake_min is not None,
            "unfinished": len(unfinished_tasks),
        },
    }


if __name__ == "__main__":
    import json
    demo = infer(
        date="2026-12-08", wake_at="10:20", wake_goal="05:30",
        unfinished_tasks=[("英语卷", "早随"), ("跑步5公里", "运动2"), ("数学卷", "高考1")],
        fitness_done=False, reading_done=False,
        all_task_count=12, unfinished_count=4,
    )
    print(json.dumps(demo, ensure_ascii=False, indent=2))
