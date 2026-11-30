# 详情屏与信息图模板

## 一、750 宽详情长图

| 平台 | 宽度 | 说明 |
| --- | --- | --- |
| 淘宝 / 天猫手机详情 | 750px | 每屏约 750×1000，单片高度建议 ≤1546px；JPG；总大小以千牛限制为准 |
| 拼多多 | 750px（≥480） | |
| 京东 | 750px（手机）/ 990px（电脑） | |
| 抖店 | 750px | |

平台尺寸会调整，以商家后台为准。

### 默认 8 屏

| 屏 | 内容 | 画面建议 |
| --- | --- | --- |
| 1 首屏 | 商品 + 核心承诺 | 商品大图 + 一句主标题 |
| 2 痛点 | 痛点 → 解决 | 左右或上下对照，痛点用灰调 |
| 3 卖点一 | 一个卖点一屏 | 大数字或特写 + 短说明 |
| 4 卖点二 | | |
| 5 卖点三 | | |
| 6 场景 | 2–3 个小场景 | 拼格或连续画面 |
| 7 细节 | 材质、工艺微距 | 2–4 个局部特写 + 标注 |
| 8 参数售后 | 规格表、包含物、保障 | 表格 + 平铺包含物 |

### 每屏模板

```text
{STYLE LOCK}
{PRODUCT IDENTITY LOCK}
Product detail page screen {n}/{total}, portrait 3:4 (will be resized to 750 px wide).
Purpose: {这屏的目的}. Visual: {构图}.
Chinese text (exact, nothing else): title "{标题}", subtitle "{副标题}"{, bullets "{…}"}.
Text large enough to read on a phone; clean layout, generous margins, no clutter.
Match product color, material, logo and details from the reference images exactly.
```

风格锁示例：

```text
DETAIL PAGE STYLE LOCK: palette {sage #8FA58C, cream #F4EFE6, charcoal #2B2B2B}; type {heavy sans titles, regular body};
light {soft daylight}; layout {generous margins, title top-left, product right}; mood {natural, premium, calm}.
```

## 二、卖点信息图

**先定文案**：1 个标题 + 最多 3 行卖点，只用用户能证明的说法，逐字拼写检查。

可读性：标题约占图高 7% 以上，正文不小于 3.5%，一张图约 12 个词以内，文字和背景对比度足够（约 4.5:1）。

| 版式 | 怎么摆 | 适合 |
| --- | --- | --- |
| 主图 + 三行 | 商品占左 45%，右侧标题 + 三行带图标的卖点 | 通用 |
| 引线标注 | 商品居中，3–4 个标签用细线指向部件 | 结构、功能多的商品 |
| 对比 | 左「本品」右「普通款」，✓/✗ 逐行 | 痛点驱动；不点名竞品 |
| 大数字 | 一个大数字（如「24H」「1200mAh」）+ 商品 + 一句解释 | 有一个硬核数据 |

```text
Ecommerce selling-point infographic, {1:1 | 3:4}.
{PRODUCT IDENTITY LOCK}
Layout: {版式}. Background: {brand gradient {hex1} → {hex2} | clean white | subtle texture}.
Headline (exact): "{HEADLINE}"
Feature rows (exact), each with a thin line icon: "{ROW 1}", "{ROW 2}", "{ROW 3}".
{Callout lines from labels to {parts}.}
Modern sans-serif typography, strong hierarchy, high contrast, generous whitespace, readable on mobile.
Spell all text exactly as given; no other text.
```

## 三、尺寸规格图

规则：**不估算任何数字**，用户没给的尺寸就不标。美国站同时标厘米和英寸。

```text
Clean product dimension infographic, 1:1, white background.
{PRODUCT IDENTITY LOCK}
Product shown {front view} at centre, {optional: a realistic adult hand beside it for scale}.
Thin dark-grey dimension lines with arrowheads and labels (exact text):
height "{26 cm / 10.2 in}", width "{7.5 cm / 3.0 in}"{, capacity "750 ml / 25 oz"}.
Labels in a clean sans-serif, perfectly legible, aligned to the lines. Minimal technical style, no other text.
```

服装尺码表：

```text
Apparel size chart image, 3:4, light background.
Top: flat sketch of the {garment} with lettered measurement arrows A (chest), B (length), C (sleeve).
Bottom: a clean table, header row "Size | A Chest | B Length | C Sleeve" and rows exactly:
{S | 52 cm | 68 cm | 60 cm}
{M | 55 cm | 70 cm | 61 cm}
Note line: "Measured flat · ±2 cm". Sans-serif, high contrast. Spell numbers exactly.
```

数字多的表格是模型最难画准的：逐个放大核对；错了就只画尺寸线，表格用 HTML/SVG 做好再合成。

## 四、使用步骤图

```text
Product usage guide infographic, {1:1 | 3:4}. {PRODUCT IDENTITY LOCK}
{3–4} numbered steps left-to-right (or top-to-bottom), each with a simple line icon or small photo and a short caption (exact):
"1 {…}", "2 {…}", "3 {…}". Clean white background, consistent icon style, readable on mobile.
```

## 五、对比图

```text
Side-by-side comparison graphic, {1:1 | 3:2}. {PRODUCT IDENTITY LOCK}
Left: our product, highlighted in brand colour. Right: "Ordinary {category}" shown in muted grey, no brand, no logo.
{4–6} criteria rows with green checkmarks for ours and grey crosses for ordinary (exact text): "{…}", "{…}".
Consistent icon style, clean infographic layout.
```

- 对比项必须有依据；没有依据就不做对比图。
- 使用前后对比：前后画面同角度同光线；不编造改善百分比。

## 六、各品类重点

| 品类 | 信息图重点 |
| --- | --- |
| 美妆 | 成分、质地、使用步骤（只写外观性描述） |
| 数码 | 规格、性能、兼容性图标 |
| 食品 | 营养信息、原料、食用方式 |
| 服装 | 尺码、面料成分、洗护说明 |
| 家居 | 尺寸、安装、材质 |

## 来源

- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/taobao-detail-long-image`、`skills/selling-point-infographic`、`skills/size-chart`、`scripts/stitch_long_image.py`
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/infographic.json`、`size-spec.json`、`comparison-chart.json`、`before-after.json`
