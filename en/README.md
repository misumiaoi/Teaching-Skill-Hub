# English · 英语课程与历史案例

A teaching skill hub built around daily classroom records.

这里按听、说、读、写保存课堂任务。七个技能共用一份私有案例索引。课堂记录、教学判断和复测结果分别保留，方便后续对话核对。

| 入口 | 主要任务 | 现有材料 |
| --- | --- | --- |
| [听力](dimensions/listening.md) | 跟读对齐、信息遗漏和复测 | 跟读汇总记录 |
| [口语](dimensions/speaking.md) | 问答、演讲、商业案例权衡与主动复述 | 课堂摘录、教师设计与观察笔记 |
| [阅读](dimensions/reading.md) | 推理、完形五维约束、七选五与语法错因 | 完形、阅读选项与错题归因记录 |
| [写作](dimensions/writing.md) | 回读、议论深度、读后续写、应用文与笔译 | 四级、雅思、高中与笔译写作记录 |

跨维度任务使用[句法与作用域](skills/syntactic-decomposition/SKILL.md)、[专项练习](skills/targeted-exercise-generation/SKILL.md)和[课堂记录](skills/lesson-record-generation/SKILL.md)。

## 在另一段对话中调用

在有本仓库读取权限的对话里，给出仓库名和编号。按 [案例目录](data/private/README.md) 查找编号，用 [JSON 索引](data/private/index.json) 读取当前版本。没有仓库访问权限的对话无法自动取得这些资料。

> 请读取 misumiaoi/Teaching-Skill-Hub 的 main 分支，从 en/data/private/index.json 取出 W001 和 W002，按 en/skills/writing-coherence-diagnosis/SKILL.md 比较两篇习作。优先引用原稿，缺失部分说明材料限制。给两位学生分别安排一次局部复写。

直接查看 [W001 原文](data/private/writing/W001.txt) 与[逐处批注](data/private/writing/W001.md)。[W002](data/private/writing/W002.md) 目前只有讨论摘要。[W003](data/private/writing/W003.md) 记录了流程图写作的动词问题。[S003](data/private/speaking/S003.md)、[S004](data/private/speaking/S004.md) 与 [W005](data/private/writing/W005.md) 收录了整理自课堂笔记的脱敏观察。

## 本地检索和检查

在仓库根目录使用 Python 3.10 或更新版本，仅依赖标准库：

```sh
python3 en/scripts/hub.py list writing
python3 en/scripts/hub.py show W001
python3 en/scripts/hub.py check
# 或使用根级双语工具：
python3 hub.py list --lang en
python3 check.py
```

check 检查索引、原文引用、内部链接、技能元数据、隐私边界及测试覆盖。判断教学质量时另用[模拟题](evaluations/synthetic.json)（共 20 题，覆盖全部 7 个技能）。只把 prompt 和对应技能交给作答者，之后由评阅者对照 expect 和 reject，记录版本、题号、实际回答、是否达到要求以及原因。出现禁止项或遗漏关键判断时记为未通过。模拟题已用于开发，不适合报告独立测评成绩。

## 资料管理与公开准备

保持当前仓库私有。原始作答可以用于本仓库内的个案分析和练习设计。模型训练另行核实授权，当前记录均排除在训练集外。提交时按 [AGENTS.md](AGENTS.md) 更新关联文件。

导出供公开审阅时，推荐使用仓库根目录的统一导出命令 `python3 hub.py export ../teaching-review`（支持 `--lang all|en|jp`）；也可单独执行 `python3 en/scripts/hub.py export ../teaching-review-en` 仅导出英语模块。目标必须是仓库外尚不存在的目录。程序自动排除 `data/private` 与 Git 历史并扫描隐私泄露，仍需人工逐份核查内容和使用权后再建立公开仓库。
