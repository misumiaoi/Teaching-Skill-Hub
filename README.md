# Teaching-Skill-Hub

中英双轨语言教学技能库（English & Japanese Teaching Skill Hub），将日常课堂观察、错因诊断、专项练习设计与复测闭环沉淀为可复用的技能与合成测评集。

| 课程 | 课堂入口 | 技能与测评 | 案例索引（私有） |
| --- | --- | --- | --- |
| [英语与历史档案](en/README.md) | [听](en/dimensions/listening.md) · [说](en/dimensions/speaking.md) · [读](en/dimensions/reading.md) · [写](en/dimensions/writing.md) | 7 个技能 · [20 条模拟测评](en/evaluations/synthetic.json) | [en](en/data/private/index.json) |
| [日语](jp/README.md) | [听](jp/listening/README.md) · [说](jp/speaking/README.md) · [读](jp/reading/README.md) · [写](jp/writing/README.md) · [语法](jp/grammar/README.md) · [词汇](jp/vocabulary/README.md) · [语用](jp/pragmatics/README.md) | 11 个技能 · [16 条模拟测评](jp/evaluations/synthetic.json) | [jp](jp/data/private/index.json) |

## 场景 → 技能直达路由

按教学任务一步定位对应技能（无需逐层翻目录）：

| 课堂场景 | 英语技能 | 日语技能 |
| --- | --- | --- |
| 听力跟读、转折修正、信息遗漏 | [listening-shadowing](en/skills/listening-shadowing/SKILL.md) | [ja-listening-diagnosis](jp/skills/ja-listening-diagnosis/SKILL.md) |
| 口语问答、演讲叙事、案例讨论、二次表达 | [speaking-feedback](en/skills/speaking-feedback/SKILL.md) | [ja-speaking-feedback](jp/skills/ja-speaking-feedback/SKILL.md) |
| 阅读 TFNG、七选五、完形五维、文章重心 | [reading-inference-diagnosis](en/skills/reading-inference-diagnosis/SKILL.md) | [ja-reading-inference](jp/skills/ja-reading-inference/SKILL.md) · [ja-zero-anaphora](jp/skills/ja-zero-anaphora/SKILL.md) |
| 作文回读、分论点重叠、续写闭环、邮件 | [writing-coherence-diagnosis](en/skills/writing-coherence-diagnosis/SKILL.md) | [ja-writing-coherence](jp/skills/ja-writing-coherence/SKILL.md) · [ja-sentence-generation](jp/skills/ja-sentence-generation/SKILL.md) |
| 长难句、非谓语、反义疑问句、助词/活用/辨析 | [syntactic-decomposition](en/skills/syntactic-decomposition/SKILL.md) | [ja-particle-analysis](jp/skills/ja-particle-analysis/SKILL.md) · [ja-conjugation-diagnosis](jp/skills/ja-conjugation-diagnosis/SKILL.md) · [ja-grammar-discrimination](jp/skills/ja-grammar-discrimination/SKILL.md) |
| 敬语、内外关系、授受视角、中英日迁移 | [syntactic-decomposition](en/skills/syntactic-decomposition/SKILL.md) | [ja-pragmatic-appropriateness](jp/skills/ja-pragmatic-appropriateness/SKILL.md) · [cross-linguistic-transfer](jp/skills/cross-linguistic-transfer/SKILL.md) |
| 专项对照练习与课堂记录归档 | [targeted-exercise-generation](en/skills/targeted-exercise-generation/SKILL.md) · [lesson-record-generation](en/skills/lesson-record-generation/SKILL.md) | 配合 [观察模板](jp/templates/observation.json) |

## 本地检索、校验与干净公开导出

在仓库根目录使用 Python 3.10+（仅标准库）：

```sh
python3 check.py                         # 全仓校验：双语技能、链接、模拟测评与隐私边界扫描
python3 hub.py list                      # 列出全部英语与日语私有案例（支持 --lang en|jp 与维度筛选）
python3 hub.py show W001                 # 按编号查看案例（支持 W001 / S003 / JP-W001 等）
python3 hub.py export ../public-hub      # 一键导出双语干净公开版（不含 data/private 与 Git 历史）
```

## 索引路径与隐私边界

在其他对话中指定仓库、语言目录与案例编号。英语历史索引及其 `raw` 和 `notes` 路径相对于 `en/`，日语索引路径相对于仓库根目录。原有 11 条记录保留原编号，日语 `W004` 由两个入口指向同一文件。

本仓库包含私有课堂材料，须保持私有。公开前执行 `python3 hub.py export ../teaching-public` 生成无历史、无 `data/private` 的干净目录并逐份人工复核后，再在新目录初始化公开仓库。
