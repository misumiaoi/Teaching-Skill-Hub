# English · 英语课程与历史案例

制作、重排或修订英语试卷、答题卷及配套答案时，默认使用[英语试卷排版](skills/english-exam-layout/SKILL.md)。每次制作答题卡默认同时提供手写版和填涂版两份独立 PDF 和供教师导入 Paper Workshop 的试题 JSON。用户另指定格式时按其要求执行。

A teaching skill hub built around daily classroom records.

这里按听、说、读、写保存课堂任务。七个教学技能共用一份私有案例索引。课堂记录、教学判断和复测结果分别保留，方便后续对话核对。

| 入口 | 主要任务 | 现有材料 |
| --- | --- | --- |
| [听力](dimensions/listening.md) | 跟读对齐、信息遗漏和复测 | 两条跟读汇总 |
| [口语](dimensions/speaking.md) | 问答、演讲与二次表达 | 课堂摘录和教师设计 |
| [阅读](dimensions/reading.md) | 推理、证据与背景知识 | 完形和阅读选项讨论 |
| [写作](dimensions/writing.md) | 回读、论证、流程和句子产出 | 四级、雅思与日语记述题 |

跨维度任务使用[句法与作用域](skills/syntactic-decomposition/SKILL.md)、[专项练习](skills/targeted-exercise-generation/SKILL.md)和[课堂记录](skills/lesson-record-generation/SKILL.md)。

## 在另一段对话中调用

在有本仓库读取权限的对话里，给出仓库名和编号。按 [案例目录](data/private/README.md) 查找编号，用 [JSON 索引](data/private/index.json) 读取当前版本。没有仓库访问权限的对话无法自动取得这些资料。

> 请读取 misumiaoi/Teaching-Skill-Hub 的 main 分支，从 en/data/private/index.json 取出 W001 和 W002，按 en/skills/writing-coherence-diagnosis/SKILL.md 比较两篇习作。优先引用原稿，缺失部分说明材料限制。给两位学生分别安排一次局部复写。

直接查看 [W001 原文](data/private/writing/W001.txt) 与[逐处批注](data/private/writing/W001.md)。[W002](data/private/writing/W002.md) 目前只有讨论摘要。[W003](data/private/writing/W003.md) 记录了流程图写作的动词问题。

## 本地检索和检查

在仓库根目录使用 Python 3.10 或更新版本，仅依赖标准库。

```sh
python3 en/scripts/hub.py list writing
python3 en/scripts/hub.py show W001
python3 en/scripts/hub.py check
```

check 检查索引、原文引用、内部链接、技能元数据及测试覆盖。判断教学质量时另用[模拟题](evaluations/synthetic.json)。只把 prompt 和对应技能交给作答者，之后由评阅者对照 expect 和 reject，记录版本、题号、实际回答、是否达到要求以及原因。出现禁止项或遗漏关键判断时记为未通过。模拟题已用于开发，不适合报告独立测评成绩。

## 资料管理与公开准备

保持当前仓库私有。原始作答可以用于本仓库内的个案分析和练习设计。模型训练另行核实授权，当前记录均排除在训练集外。提交时按 [AGENTS.md](AGENTS.md) 更新关联文件。

仅导出英语模块供审阅时，在仓库根目录执行 `python3 en/scripts/hub.py export ../teaching-review`，目标必须是仓库外尚不存在的目录。程序仅复制七个技能的说明和界面配置，以及模拟测评文件。仍需人工逐份核查内容和使用权，确认后在新目录建立全新仓库。原仓库及其提交历史继续保持私有。
