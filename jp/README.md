# 日本語 · 日语课程

目录使用 `jp`，数据中的语言代码使用 `ja`。按课堂任务选择入口，考试资料可关联多个维度。

* [听力 · 聴解](listening/README.md)
* [口语 · 会話](speaking/README.md)
* [阅读 · 読解](reading/README.md)
* [写作 · 作文と記述](writing/README.md)
* [语法 · 文法](grammar/README.md)
* [词汇 · 語彙](vocabulary/README.md)
* [语用 · 語用論](pragmatics/README.md)

考试入口为 [JLPT](assessments/jlpt/README.md)、[J.TEST](assessments/jtest/README.md)、[EJU](assessments/eju/README.md)。

## 首批技能（共 11 项）

按首次开发顺序分组，编号不代表学生等级：

* P0 · [日语句子生成](skills/ja-sentence-generation/SKILL.md)
* P0 · [相似语法辨析](skills/ja-grammar-discrimination/SKILL.md)
* P0 · [日语阅读推理](skills/ja-reading-inference/SKILL.md)
* P0 · [日语助词与格关系](skills/ja-particle-analysis/SKILL.md)
* P1 · [日语活用诊断](skills/ja-conjugation-diagnosis/SKILL.md)
* P1 · [日语省略与指代](skills/ja-zero-anaphora/SKILL.md)
* P1 · [日语听力诊断](skills/ja-listening-diagnosis/SKILL.md)
* P1 · [日语语用与敬语](skills/ja-pragmatic-appropriateness/SKILL.md)
* P2 · [日语口语反馈](skills/ja-speaking-feedback/SKILL.md)
* P2 · [日语写作连贯性](skills/ja-writing-coherence/SKILL.md)
* P2 · [中英日跨语言迁移](skills/cross-linguistic-transfer/SKILL.md)

合成测评集见 [evaluations/synthetic.json](evaluations/synthetic.json)（16 题，覆盖全部 11 个技能）。

## 课堂资料与本地工具

从[日语案例目录](data/private/README.md)与[日语案例索引](data/private/index.json)取出编号对应的仓库根目录相对路径。历史记录 [W004](../en/data/private/writing/W004.json) 原件保留在 `en/`；新增记录保存在本模块 `data/private` 下，按 `JP-L001`、`JP-S001`、`JP-R001`、`JP-W001` 分配编号。

复制[观察模板](templates/observation.json)后填写材料出处、首答、提示和复答。能力项用 `null` 表示尚未测量，测量后记录任务、结果与判据。真实作答默认排除在模型训练集外。各模块中的模拟任务与教师参考仅用于课堂设计。

在仓库根目录执行：

```sh
python3 hub.py list --lang jp
python3 hub.py show JP-W001
python3 hub.py export ../teaching-review-jp --lang jp
python3 check.py
```
