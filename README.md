# 每日复盘法 · Daily Review Method

> 把「今天学了多久」升级成一套**数据驱动、可自动化、AI 替你整理、但绝不替你思考**的每日复盘流程。
>
> 三步法 · 四大核心思维 · 数据预填问卷 · 「只知道事实、不知道感受」的提问边界。

**中文** | [English summary](#english-summary)

---

## 一句话

大多数人每天的学习记录只有一个数字：学了几小时。但真正决定明天进步的，不是「学了几小时」，
而是**「哪几个时段没做好、为什么没做好、明天具体改哪一件」**。

本仓库把《高三突围》里的「每日复盘三步法」和「四大核心思维」，做成一套每天 10 分钟就能跑完、
且越跑越了解自己的流程。

---

## 它解决什么问题

| 常见做法 | 问题 | 本方法的对策 |
|---|---|---|
| 只记时长 | 知道学了 9 小时，但不知道哪 3 小时在划水 | 分段计时 + 专注比，低效时段单独追因 |
| 任务清单只打勾 | 只知道「没做完」，不知道为什么没做完 | 未完成任务必须归因，且原因尽量由数据推断，不靠回忆 |
| 复盘靠感觉 | 「今天状态不错」——第二遍就忘 | 五维打分 + 固定字段，可跨天对比趋势 |
| 复盘变成写作文 | 每天写一大段，写三天就放弃 | 结构化问卷，点选为主，手写只留「数据答不了」的部分 |
| 焦虑没人管 | 考砸了就自我否定，或假装没事 | 四大思维框架：先判维度，再引原文作答 |

---

## 三步法

1. **时间任务复盘**：今天每段时间做了什么、哪块没做好、当时发生了什么。
2. **整体性复盘**：那句「积极主动的态度 / 针对高考 / 最应该做 / 最重要的事」今天都占住了吗。
3. **客观打分**：五维量化（方法习惯 / 策略方向 / 应试技巧 / 知识掌握 / 学习能力），不靠情绪。

> 方法论原文与判据见 [`docs/four-thinking-guide.md`](docs/four-thinking-guide.md)，
> 书里「四大核心思维」的逐页原文基线见 [`docs/source-text-four-thinking.md`](docs/source-text-four-thinking.md)。

---

## 数据预填：问卷只问「数据答不了的事」

这是本方法区别于普通复盘模板的核心。

**能从记录里查到的事实，一律不问用户。** 例如：

- 睡眠记录显示今天 10 点起床 → 「5:30 起床」这条原则**自动判定没做到**，用户不用再打勾；
- 健身表显示当天没打卡 → 跑步类任务没完成的原因**自动填「健身表当日未打卡」**；
- 计时数据显示某个时段专注比很低 → **这个时段必须单独问「当时发生了什么」**，因为数据知道你没专注，但不知道你在想什么。

推断出来的原因一律带 `【推断·来源】` 标记，用户扫一眼、不对就改，不需要从零写。

> 边界：数据能判「有没有做」，判不了「当时脑子里在想什么」。后者必须由本人回答。
> 详见 [`scripts/survey_infer.py`](scripts/survey_infer.py) 与 [`config.example.json`](config.example.json)。

---

## 怎么用

本仓库是**方法与框架**，不绑定任何特定工具。你可以：

1. 直接读 [`docs/four-thinking-guide.md`](docs/four-thinking-guide.md) 照着做纸面复盘；
2. 用 [`scripts/survey_infer.py`](scripts/survey_infer.py) 作为「数据预填」的实现参考，接你自己的数据源；
3. 按 [`config.example.json`](config.example.json) 把表名、字段名、路径换成你自己的。

数据源至少需要：**每日作息/睡眠、任务清单、计时记录、健身与阅读打卡**。缺哪项，就少问哪一项。

---

## 隐私

- 本仓库**不含任何个人数据**：没有表单 ID、没有令牌、没有本地路径、没有学习内容。
- 「原文基线」类文档是从公开出版物《高三突围：高三党从入门到精通》逐页摘录，仅用于学习方法的引文核对，
  版权归原作者；如涉版权问题请联系删除。
- 你在自己环境里跑，数据只在你自己的设备 / 你的私有仓库里。

---

## 更新日志

见 [`CHANGELOG.md`](CHANGELOG.md)。每次方法或脚本更新都会在此登记「改了什么、为什么改」。

---

## English summary

A data-driven daily-review workflow for students preparing for high-stakes exams.
Three steps (time-and-task review → holistic review → objective scoring), a four-thinking
framework for turning anxiety into actionable analysis, and a survey engine that **only asks
what the data cannot answer** — facts (sleep, attendance, focus ratio) are pre-filled from your
records, feelings are asked one by one.

No personal data, no table IDs, no tokens in this repository — bring your own data sources.

---

## License

MIT
