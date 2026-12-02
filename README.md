<p align="right"><sub><i>Katsuragi Lilja, with her Mom Katsuragi Misato, will return in Mobile Suit Gundam: Hathaway's Flash III</i></sub></p>

# Zeonic Corporation · Letter of Appointment (U.C.0076)

用 LaTeX 复刻一份吉翁公国军工企业的人事任命书 —— 原稿是一张 0.35 MB 的单页 HTML（`zeonic_offer_letter_UC0076.html`），本工程把它改写为**可编译、可改字、可印刷**的 LaTeX 模板，并逐处对齐原稿的尺寸、字体、配色与版面节奏。

正文的文字内容（人名、编号、职位、地址、日期、条款）全部集中在 `main.tex` 顶部的宏里，改一行即可换一套设定；版式则完全交给 `zeonic-letter.sty`，与文字解耦。

![并排对比：左为原始 HTML，右为 LaTeX 重制](docs/compare.png)

## 结果

| 产物 | 说明 |
| --- | --- |
| `main.pdf` | 矢量 PDF，A4，单页，文字可选中、可搜索 |
| `zeonic_offer_letter_UC0076_1200dpi_latex.png` | 1200 dpi 位图，9922 × 14032 px，物理尺寸 210.0 × 297.0 mm |
| `docs/render-latex.png` | 150 dpi 预览图，用于文档展示 |

PNG 由 `build.py` 从 PDF 栅格化得到，因此字形是**真矢量**放大，不是位图插值；写出时同时注入 `pHYs` 标记，在 Photoshop / InDesign 里打开即按 A4 实尺放置，不会变成“96 dpi 的超大图”。

左（`docs/reference-html.png`）是原稿直接打印的结果，右（`docs/render-latex.png`）是 LaTeX 版本。两者按同一分辨率 150 dpi 渲染，可逐像素比对。

## 环境

| 组件 | 版本 / 说明 |
| --- | --- |
| TeX 发行版 | TeX Live 2026（需含 `xetex`、`fontspec`、`tikz`） |
| 编译引擎 | **XeLaTeX**（依赖 `fontspec` 直接调用 TTF，不能用 pdfLaTeX） |
| Python | 3.10+，仅导出 PNG 时需要：`pymupdf`（`fitz`）、`Pillow` |
| 字体 | 已随仓库提供，无需系统安装 |

字体放在 `assets/fonts/`，由原稿内嵌的 WOFF2 完整版转换而来，并通过 `fontTools` 实例化出静态字重，避免 XeTeX 无法选择可变字体轴的问题：

| 字族 | 用途 | 字重 |
| --- | --- | --- |
| Cinzel | 标题、密级章、表格标签、地址抬头 | 400 / 600 / 700 / 800 |
| EB Garamond | 正文、表格内容、页脚 | 400 / 700，斜体 400 |
| Mrs Saint Delafield | 手写签名 | 400 |

> 原稿内嵌的是**子集化**字体（Cinzel 仅 82 个字形、EB Garamond 仅 135 个）。直接拿子集做模板，一旦把 `Mr. Edward Mass` 改成别的名字就会掉字，所以这里换成了完整字库。

## 编译

```bash
xelatex main.tex          # 跑两遍，第二遍才把 overpic 的页面锚点定住
xelatex main.tex
```

或者一条命令出齐 PDF 与 PNG：

```bash
python build.py           # PDF + 1200 dpi PNG
python build.py --pdf     # 只要 PDF
```

## 目录

```
.
├── main.tex                  # ← 改这里：全部可自定义内容
├── zeonic-letter.sty         # 版式：尺寸、字体、颜色、表格、印章
├── build.py                  # 编译 + 1200 dpi 导出
├── zeonic_offer_letter_UC0076.html   # 原始设计稿
├── assets/
│   ├── fonts/                # Cinzel / EB Garamond / Mrs Saint Delafield
│   ├── emblem.png            # 圆形徽记（页眉 + 印章中心）
│   ├── wordmark.png          # ZEONIC 字标
│   ├── flag.jpg              # 吉翁国旗
│   ├── badge.png             # 页脚立体徽章
│   ├── paper.png             # 纸张径向渐变（600 dpi）
│   └── grain.png             # 可无缝平铺的纸张颗粒（1 英寸 @1200 dpi）
└── docs/                     # README 用预览图
```

## 自定义

`main.tex` 开头按用途分成八组，每组都是普通 `\newcommand`，改值即可，不必碰版式：

| 组 | 宏 | 默认值 |
| --- | --- | --- |
| 人名 | `\ZLaddresseeName` | Mr. Edward Mass |
| | `\ZLcitizenID` | Z3-0109-3724 |
| | `\ZLsalutation` | Dear Mr. Mass, |
| | `\ZLsignatoryName` / `\ZLsignature` | Dr. Minovsky / Minovsky |
| | `\ZLsignatoryTitle` | Chief Technical Director |
| 职位 / 领域 | `\ZLposition` | Engineer, Mechanical Control Research & Development (Grade III) |
| | `\ZLdivision` | Classified — to be disclosed upon commencement of duty |
| 日期 | `\ZLletterDate` | 14 MARCH, U.C.0076 |
| | `\ZLreplyDeadlineDate` | 20 March, U.C.0076 |
| | `\ZLreportDate` / `\ZLreportTime` | 1 April, U.C.0076 / 08:00 hours |
| | `\ZLinductionRange` / `\ZLprobation` | 1–5 April, U.C.0076 / Six (6) months |
| 地址 | `\ZLreportSite` | Gate 3, Zeonic Headquarters, … |
| | `\ZLaddressBlock` / `\ZLtelephone` / `\ZLfacsimile` / `\ZLemail` | 页脚通讯栏 |
| | `\ZLcompanyName` / `\ZLcompanyNameShort` | ZEONIC CORPORATION / Zeonic Corporation（署名行） |
| 文号 | `\ZLrefNo` / `\ZLdepartment` / `\ZLclassification` | ZC-0076-0412 / PERSONNEL BUREAU / CLASSIFIED |
| 表格 | `\ZLrowReplyDeadline` … `\ZLrowBenefits` | 八行条款 |
| 正文 | `\ZLparagraphOne` / `\ZLparagraphTwo` / `\ZLnoteText` / `\ZLtribute` / `\ZLclosing` / `\ZLsignoff` | 信件段落 |
| 标语 | `\ZLslogan` / `\ZLsloganSub` | SIEG ZEON! / For the glory of the Principality of Zeon |

换名字的注意事项：

- `\ZLsignature` 是手写体（Mrs Saint Delafield），只适合拉丁字母；换成中文会掉字，此时把签名改成空串即可。
- 姓名变长时，`\ZLaddresseeName` 所在行会自动换行，`to` 区块的高度会随内容自适应。
- 表格行高按 CSS 的行盒模型计算（见下），一格里写两三行也不会挤压。

## 实现要点

这一节解释为什么这样写，方便日后改动时知道哪里会牵一发动全身。

**1. 一切尺寸以 CSS 像素为单位。** 原稿的每条尺寸都写成 `px`，本模板沿用同一套数字，统一乘以 `0.75pt`（即 1 CSS px = 1/96 英寸）换算。`zeonic-letter.sty` 里的 `\zlpx{46}` 就是“46 个 CSS 像素”，与 HTML 里的 `padding: 46px` 一一对应，改版式时可以直接照抄原稿的数字。

**2. 行高必须按“行盒”复刻，不能只对齐基线。** CSS 的 `line-height:1.42` 给出的是一个比字形更高的行盒，文字在其中居中（半行距）。TeX 的 `\vbox` 高度是“首行高度 + (行数−1)×基线距 + 末行深度”，比 CSS 少一个半行距。所以所有文本块都过一遍 `\ZLmake` + `\ZLfit`：先量出盒子的实际墨迹高，再按 `(行数×行高 − 墨迹高)/2` 上下补白。少这一步，每个段落会往上飘 6 px，一页下来错位 40 px。

**3. 表格是手绘的，不是 `tabular`。** 原稿每行高 26.61 px（8 px 内边距 + 17.608 px 行盒），`tabular` 的 `\extrarowheight` + `\arraystretch` 组合很难精确命中，且 `p{}` 列里一旦有 `\color` 就会多出一个空行。这里改成每行一张 TikZ 图：先测量单元格文本占几个行盒，行高 = 行数 × 17.608 + 9 px，再画底纹、细线、单元格文字。行高因此是算出来的，不是试出来的。

**4. 页面框架用 TikZ 叠加。** 红条、双层细边框、四角红角标都是 `remember picture, overlay` 的绝对定位，不占版面；正文则走正常竖直堆叠，条目之间的间距逐个对应原稿的 `margin`。

**5. 纸张质感分两层。** 底色是径向渐变（`radial-gradient` 三档色标），预先算成 600 dpi 的 `paper.png`；颗粒则是 1 英寸见方的可无缝平铺噪声 `grain.png`，按 1 英寸网格铺满整页。两者叠起来才是原稿那种旧纸的观感。渐变和噪声在 CSS 里本来就是位图效果，用 LaTeX 原生语法无法等价表达，所以只把纹理做成素材，其余（文字、线、印章、页脚）全部是矢量。

**6. 印章。** 原稿是内嵌 SVG：一段不规则红色底形 + 金色圆环 + 中心徽记。这里把 SVG 的贝塞尔路径逐段转写成 TikZ 的 `.. controls ..`，再叠上圆环与徽记位图，最后整体旋转 10°。

**7. 字距。** CSS 的 `letter-spacing` 单位是 px，fontspec 的 `LetterSpace` 单位是 1/100 em，换算关系是 `100 × ls_px / fs_px`。标题 `letter-spacing:5px` 配 21 px 字号即 `LetterSpace=25`（最终微调到 25 使墨迹宽度与原稿一致）。

**8. 商标标记用字符，不画圈。** 原稿的 ® 是拿 Arial 的字母 `R` 加一圈 1 px 边框拼出来的，小字号下圆圈与字母经常对不齐。现在 HTML 与 LaTeX 都直接用 U+00AE 字符（EB Garamond 自带该字形），LaTeX 侧为 `\ZLregmark`，只需调字号与抬升量。

## 已知差异

- **背景纹理**：原稿的 SVG 噪点由浏览器按 96 dpi 栅格化后放大，印出来是约 0.3 mm 的柔和斑块；这里改用 1200 dpi 生成的真细颗粒，观感更接近真实纸张，但与原稿逐像素比对时高频部分不同。
- **元信息行**：`REF. / DATE / DEPT. / CLASSIFIED` 用 `\hfill` 复刻 `space-between`，位置取决于各段的实际宽度，与浏览器排版可能相差数像素。
- **渐变**：径向渐变是 3 档色标的近似拟合，色值与原稿一致，过渡曲线肉眼不可辨，但取色比对会有 1–2 个色阶的偏差。

## 致谢

最后，向传奇**偶研彗星**——**噶斯巴尔·扎维·乌昂**以及传奇**高槻马士文**——**博多徽太郎**致敬：U149，启动！
