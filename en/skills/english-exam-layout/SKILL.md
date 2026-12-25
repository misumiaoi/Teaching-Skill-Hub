---
name: english-exam-layout
description: 重排、制作或修订英语试卷、模拟卷、专项练习卷及配套答案时使用。适用于 Word、PDF、扫描件或文本输入，默认输出适合双面打印的中英分字体 A4 PDF。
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

## 导出与验收
- 默认学生卷与已有参考答案分别输出 PDF，按原卷名和卷别命名。仅要求其中一份时按范围交付。未提供答案时不自行生成。检查学生卷的页眉、书签、批注和隐藏文字，避免泄题。
- 渲染全部页面核对分页、对页、行尾、表格、图片和书写区。检查字体嵌入与中文显示，放大检查英语撇号、逗号、引号和短横线。重点检查 teacher’s、students’、don’t、In class, we read. 的实际字形与间距。测试文字仅供校样，禁止添加到试题。
- 逐题比对原稿与导出文本，核对题号连续性、每题选项数、填空位置、图表数据、分值及答案映射。另查灰度预览。修复后重验受影响页面及后续分页，说明仍未解决的问题。
