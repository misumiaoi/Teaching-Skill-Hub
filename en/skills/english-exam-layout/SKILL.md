---
name: english-exam-layout
description: 重排、制作或修订英语试卷、模拟卷、专项练习卷、空白答题卷、答题卡、试卷工坊 JSON 及配套答案时使用。适用于 Word、PDF、扫描件或文本输入，默认输出适合双面打印的中英分字体 A4 PDF。
---
# 英语试卷排版

用户当次指定的版式、文件格式和交付范围优先。单纯讲题、批改或分析时无需重新排卷。

## 核对原稿
先列出卷名、时长、分值、题号范围、分节、答题要求、图表及答案对应关系。检查 Word 表格、浮动对象、图表数据和下划线，扫描件逐页核对 OCR。原卷题序、措辞、大小写、强调、空格的答题功能及分值保持原样。对读不清的内容或疑似原题错误，单独告知教师，避免在学生卷内补写答案。保留原件，材料只用于当前任务。

## 版面与阅读顺序
- A4 纵向，左右各 17 mm，上下各约 15 mm。页眉小字标识地区和科目，页脚显示卷别、当前页和总页数。只使用原稿已有的考试信息。
- 首页先居中排中文主标题。地区、学年度与考试名称一行约 15 pt，科目卷名另起一行约 22 至 24 pt，加粗。其下为时长、分值和班级姓名栏。遇到单行标题或全英文卷，按原稿调整。
- 考试信息下加细分隔线，再开始正文一级标题，例如 I. Grammar and Vocabulary。各大题同级，Section 和题号范围降一级，篇名再降一级。续页用简短页眉指明所属部分。标题和 Directions 随首段或第一题排在同页。
- 英文、数字、英文标点使用 Source Serif 4，中文与中文标点使用思源黑体简体中文。嵌入常规和粗体，原文斜体使用相应字形。英文优先匹配，中文回退。缺字体时先安装或随文档加载，无法取得时说明替代方案。
- 正文约 12 至 12.6 pt，行高 1.4 至 1.55，段后约 0.5 em。正文、题干、选项、说明、表格文字及答案均左对齐，右缘自然。关闭分散对齐、自动断词和额外字距。英文所有格与缩写撇号紧贴单词，英文逗号前无空格，后接普通单词时留一个半角空格。千分位、网址、代码、引文标点组合及作答空白按原意保留。

## 分页
1. 每道选择题将题号、题干、全部选项视作一组，页尾放不下时整组移到下一页。短选项可四列或两列，长选项单列悬挂缩进。保持 A 至 D 的原始顺序。
2. 语法填空、选词填空、完形、句子还原各自争取一页排完。词库和选项表保留边界，一题一行的表格按行防拆。填空用固定宽度下边线和居中题号，题号与横线一起换行。
3. 阅读材料与配套题目能同页时同页。双面长边翻转时，长文优先放偶数左页，配套题组放相邻奇数右页。按实体装订顺序计入封面。图表与标题、单位、图例、来源和关联说明同页。重绘须核对比例、数值和顺序。
4. 概要、翻译和作文根据字数与分值留足书写横线。题目和对应书写区尽量同页，独立答题卡按原卷要求处理。
5. 先调整段间距和选项列数，再小范围调整字号。紧凑表格或完形正文尽量保持 10.5 pt 以上。超过整页时允许增加页数，长文在完整段落间续排并标注篇名；超长单题确需拆页时在完整小问之间断开，重复必要条件并告知教师。禁止压扁字体、裁切或固定套用样卷页数。

## 印刷配色与样式
参考 [Li 工作台的莫兰迪配色](https://github.com/Li-ma21/li-workspace-builder/blob/main/SKILL.md)。纸面白底，深褐灰正文，奶白说明区，灰绿强调线，灰蓝表格分区，浅米咖细边框。灰粉仅用于教师版少量标记。浅色只作辅助，题号、答案、图例均须可在黑白复印时辨认。使用 HTML 时可直接采用下列基础样式，其他工具按相同参数设置。

```css
@page { size: A4; margin: 15mm 17mm; }
body { font: 12pt/1.48 "Source Serif 4","Source Han Sans CN VF","Source Han Sans CN",serif; color:#4A443B; background:white; }
p,li,td,th,.stem,.choice,.directions,.answer { text-align:left; letter-spacing:normal; word-spacing:normal; hyphens:none; }
p { margin:0 0 .5em; widows:3; orphans:3; }
.paper-title { text-align:center; font-size:23pt; font-weight:700; }
h1,h2,h3,.directions { break-after:avoid; }
.question,tr,figure,.bank,.prompt { break-inside:avoid; }
.directions { background:#F2EDE3; border-left:3pt solid #8FA089; padding:6pt 9pt; }
table { border-collapse:collapse; border-top:1.5pt solid #9AA5B0; }
td,th { border-bottom:.6pt solid #C8BDA9; padding:3pt 5pt; }
.blank { display:inline-block; min-width:3.5em; text-align:center; white-space:nowrap; border-bottom:1px solid currentColor; }
```

## 配套答题卷与 Paper Workshop

整套英语考试默认同时生成独立空白答题卷 PDF。附一份供教师二次编辑答题卡的试题 JSON，和学生材料分开交付。原有参考答案仍单独保存。只改单页、指定单份文件或随堂练习直接在题下作答时，遵循用户范围。已有答题卷时先核对原版。禁止将答案、批注、学生作答、身份信息或登录数据写入空白卷与导入文件。

### 先建立题号对应表
从试题原稿提取分节、印刷题号、子题号、选项范围、作答方式、空数、已知分值、字数与所需书写空间。每个独立作答的小题对应一个位置，阅读材料和 Directions 不占号。作文的内容要点不单独编号。保留原卷题下的作答要求；如明确改用独立答题卷，才酌情移除重复横线。原卷未定分值时空白卷不标分，JSON 的 score 用 0 占位并告知教师。

### 从同一对应表生成两个版本
1. 直接排版空白 PDF，沿用本技能字体、颜色和页眉。首页标明卷名、答题卷及姓名班级栏。选择题按区段每组约五题，不跨题型混排。按实际字母范围设填写框，十一选十允许 A 至 K，六选四允许 A 至 F。多选题留够多个字母。语法填空和听力填词逐空留线，翻译按题留行。英文概要、作文及续写使用横线，按字数上限每行约 8 至 10 词再留两行，保留必要的开头、分段提示和格式。大题尽量整页留足空间。普通手写卡不得宣称可机读。
2. 生成 UTF-8 试题 JSON，供 [试卷工坊](https://github.com/ghost3500/paper-workshop) 的「导入试题 JSON」使用。按 0.8.8 的 [导入逻辑](https://github.com/ghost3500/paper-workshop/blob/main/public/app.js) 与 [答题卡映射](https://github.com/ghost3500/paper-workshop/blob/main/public/answer-card.js) 核对。PDF、DOCX 和扫描件先在上游解析。此 JSON 用于制作答题卡，body 可仅含作答提示，不能替代完整试题原稿。

最小导入样例（节选的三道模拟题）：

```json
{
  "settings": {
    "title": "英语练习",
    "showNumbers": false,
    "answerMode": false
  },
  "questions": [
    {
      "number": 11,
      "kind": "single",
      "type": "单选题",
      "body": [
        {
          "text": "Choose one letter (A–K)."
        }
      ],
      "answer": [],
      "score": 1,
      "blank": 0
    },
    {
      "number": 12,
      "kind": "fill",
      "type": "语法填空",
      "body": [
        {
          "text": "Fill in one blank: ____."
        }
      ],
      "answer": [],
      "score": 1,
      "blank": 0
    },
    {
      "number": 13,
      "kind": "essay",
      "type": "书面表达",
      "body": [
        {
          "text": "Write 120–150 words."
        }
      ],
      "answer": [],
      "score": 0,
      "blank": 0
    }
  ]
}
```

- settings.showNumbers 设为 false，保留 q.number，避免节选题从 1 重排。重复编号、复合编号需同时在提示中保留原分节与编号，并核对导出预览。questions 中 body 为文本令牌数组，answer 始终为空数组。不要在提示里放装饰性连续下划线，工坊会据此计算空数。
- 依据实际作答方式显式指定 kind。单选、完形单选、选字母的选词与还原题用 single，多选用 multiple，填词用 fill，翻译及简答用 essay。英语写作为保留英文横线默认用 essay，并在 type 写明实际题型；只有明确要求方格时才用 composition。工坊的普通解答区可能为空白，需在编辑器调整高度或补横线。无法确认时保留普通空间并标记待核。
- 在工坊内导入后打开答题卡，逐项核对分组、题号、空数和书写区高度，再独立导出。软件界面及导出字体可能不同，正式印发以直接排版并检查过的 PDF 为准。未实际操作客户端时明确说明验证范围。无需安装软件即可直接使用 PDF。
- 按题号比对试题卷、空白卷、JSON 和已有答案，检查首末题、遗漏、重复、非连续编号、可确定分值之和及跨页。检查 JSON 能解析、questions 非空、无答案字段内容和远程资源。题序调整后同步更新所有文件。只使用公开格式，自行生成数据，避免复制上游程序。

## 导出与验收
- 整卷默认将学生卷、空白答题卷、已有参考答案分别输出 PDF，按原卷名和卷别命名。仅要求其中一份时按范围交付。未提供答案时不自行生成。检查学生卷的页眉、书签、批注和隐藏文字，避免泄题。
- 渲染全部页面核对分页、对页、行尾、表格、图片和书写区。检查字体嵌入与中文显示，放大检查英语撇号、逗号、引号和短横线。重点检查 teacher’s、students’、don’t、In class, we read. 的实际字形与间距。测试文字仅供校样，禁止添加到试题。
- 逐题比对原稿与导出文本，核对题号连续性、每题选项数、填空位置、图表数据、分值及答案映射。另查灰度预览。修复后重验受影响页面及后续分页，说明仍未解决的问题。
