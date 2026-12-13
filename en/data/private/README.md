# 课堂材料检索

[机器索引](index.json)按案例编号定位文件，索引及记录内的相对路径从 en 目录解析。subject 仅为仓库内的匿名代号，不关联真实姓名或联系方式；新增记录一律使用匿名字母代号（H–M 等）。空值表示没有学生作答主体。跨案例比较先确认代号与任务。

| 编号 | 维度 | 代号 | 任务 | 来源层级 |
| --- | --- | --- | --- | --- |
| [L001](listening/L001.json) | 听力 | A | 影子跟读 | 课堂汇总 |
| [L002](listening/L002.json) | 听力 | B | 影子跟读 | 课堂汇总 |
| [S001](speaking/S001.json) | 口语 | C | 评价方式的选择 | 二手摘录 |
| [S002](speaking/S002.json) | 口语 | 教师 | 个人经历演讲 | 教师笔记 |
| [S003](speaking/S003.json) | 口语 | H | 商业案例讨论与权衡表达 | 课堂观察 |
| [S004](speaking/S004.json) | 口语 | I | 雅思口语事件扩充与主动复述 | 课堂笔记 |
| [R001](reading/R001.json) | 阅读 | A | 上海地铁中文完形 | 教师回忆 |
| [R002](reading/R002.json) | 阅读 | A+B | 四级阅读第47、48题 | 课堂讨论 |
| [R003](reading/R003.json) | 阅读 | B | 联考阅读第一篇 | 答案记录 |
| [R004](reading/R004.json) | 阅读 | J | 高考七选五篇章结构与读后续写构思 | 课堂笔记 |
| [R005](reading/R005.json) | 阅读 | K | 高一语法填空错题归因与专项巩固 | 错题归因 |
| [W001](writing/W001.json) | 写作 | D | 四级议论文章节衔接 | 原文 |
| [W002](writing/W002.json) | 写作 | E | 四级议论文分论点 | 讨论摘要 |
| [W003](writing/W003.json) | 写作 | F | 雅思雨水流程图 | 原文 |
| [W004](writing/W004.json) | 写作 | G | J.TEST 记述问题 | 教师观察 |
| [W005](writing/W005.json) | 写作 | L | 高中应用文与读后续写习作诊断 | 课堂批注 |
| [W006](writing/W006.json) | 写作 | M | 笔译实务与议论文深度结构训练 | 课堂笔记 |

原始粘贴文本见 [W001](writing/W001.txt) 和 [W003](writing/W003.txt)。教学批注与观察笔记见 [S003](speaking/S003.md)、[S004](speaking/S004.md)、[W001](writing/W001.md)、[W002](writing/W002.md)、[W003](writing/W003.md) 和 [W005](writing/W005.md)。

source 记录课堂出处，obs 保存观察或摘要，next 是建议的后续任务。review 表示批注复核状态。training 默认 excluded，课堂调取和学生练习不自动构成模型训练授权。训练前另行确认用途和授权范围，按学生与题源隔离训练集和测评集。
