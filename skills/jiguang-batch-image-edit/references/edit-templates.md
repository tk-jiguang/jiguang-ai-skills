# 改图模板

每个模板都先放商品一致性锁（`{PRODUCT IDENTITY LOCK}`：形状、颜色、Logo 和文字、部件），再写改动。英文模板可以直接用。

## 一、换背景

```text
Edit the supplied real product photograph. {PRODUCT IDENTITY LOCK}
Replace only the surrounding scene with {new background}.
Keep the product itself unchanged: preserve its exact shape, proportions, packaging, cap, logo, label text,
material and visible details. Do not redesign, relabel, duplicate or obscure the product.
Match the new background's lighting direction; {contact shadow rule}.
Seamless composite, clean natural edges, no edge halo, no added text.
```

| 变体 | `{new background}` | `{contact shadow rule}` |
| --- | --- | --- |
| 纯白底（主图用） | pure white seamless #FFFFFF, even studio lighting | soft contact shadow only directly under the product |
| 生活场景 | {场景描述}, natural light | matching ambient light, realistic reflection and shadow |
| 渐变底（品牌图） | {颜色} gradient studio backdrop | studio rim light matching the gradient tone |
| 节日氛围 | {节日场景} with props such as {松枝/雪/花/枫叶} | lighting tone matching the season |

换成纯白底后，可以用 `python3 scripts/check_main_image.py <图片>` 检查白底和占比（需 pip install pillow numpy）。

品类注意：

| 品类 | 换背景时保留 |
| --- | --- |
| 美妆 | 瓶身光泽、料体透明度、烫金标签；新背景补柔光和一致的瓶身反光 |
| 数码 | 金属质感、屏幕内容、按键细节；补冷光源和设备反光 |
| 食品 | 新鲜度、酱汁光泽；环境光色温和食物匹配 |
| 服装 | 面料褶皱、纹理、缝线 |
| 家居 | 木 / 陶瓷 / 金属的反光特性 |
| 首饰 | 切面火彩、金属光泽 |

## 二、SKU 换色

```text
Edit this product photo. {PRODUCT IDENTITY LOCK}
Change only the {body | fabric | case | upper} colour from {current colour} to {colour}.
Apply the new colour with a realistic material response, keeping the original finish ({matte | glossy | metallic | knit}),
texture, shading and highlights. Material texture pattern preserved.
Do NOT change: {logo colour, lid, zipper, stitching, sole, buttons, background}. Logo and branding stay in their original colour.
Same framing, same angle, same lighting. No other edits.
```

`{colour}` 写成「颜色名 + 色值」，例如 `Navy Blue (#1F2A44)`。批量生成多色时用 jobs 脚本的 `VARIANTS`。

| 品类 | 换色注意 |
| --- | --- |
| 服装 | 保留面料褶皱走向、缝线、五金；丝绸有高光、棉麻偏哑光 |
| 鞋 | 保留鞋型、鞋底、车线、扣件；只改鞋面主色 |
| 数码 | 保留外壳工艺（阳极氧化 / 塑料 / 皮革）的质感 |
| 家居 | 保留器型和釉面 / 木纹 |
| 美妆 | 保留瓶身质感（磨砂玻璃 / 亚克力 / 金属） |
| 首饰 | 保留切工和镶嵌，只改金属色或宝石色 |

多色网格（一张图里展示全部颜色）：

```text
Product colour variants grid. {PRODUCT IDENTITY LOCK}
{N} identical units of the same product in a neat row / grid, each in one colour: {颜色 1}, {颜色 2}, {颜色 3}.
Same angle, same size, same lighting, pure white background. Form, logo and details identical; only the main colour differs.
```

## 三、节日化

```text
Seasonal re-styling of the supplied product photo. {PRODUCT IDENTITY LOCK}
Change only the setting to a {节日} atmosphere with thematic props: {道具}.
Season-matched lighting and colour temperature on the environment.
Product appearance unchanged; product remains the focal point, props are background only.
```

| 节日 | 道具 |
| --- | --- |
| 圣诞 | 松枝、红丝带、暖色光斑、雪花 |
| 春节 | 红金配色、中国结、灯笼（点到为止） |
| 情人节 | 玫瑰、粉色丝带 |
| 万圣节 | 南瓜、暖橙灯光 |
| 夏日 | 冰块、薄荷叶、水花、阳光 |
| 秋日 | 枫叶、暖毯、肉桂 |

## 四、本地化（同一商品，不同市场）

```text
Market localization edit for {目标市场}. {PRODUCT IDENTITY LOCK}
Keep the product identical to the reference. Adapt only the aesthetic, environment{, model} and text for {目标市场}:
{本地化调整}. {Text (exact): "…"}
Culturally authentic, restrained use of cultural elements, product appearance always preserved.
```

| 市场 | 本地化方向 |
| --- | --- |
| 美国 | 简洁现代、英文文案、多元肤色与身材 |
| 欧洲 | 极简、自然原木、成分与环保信息透明 |
| 东南亚 | 色彩鲜明、性价比卖点、本地面孔、可加促销感 |
| 日本 | 留白、精致细节与工艺 |
| 中东 | 奢华金色、着装保守；避开猪、酒精、暴露元素；阿语从右往左 |

## 五、图片文字翻译（保持版式）

先逐张看图，列出「原文 → 译文」表给用户确认，再写每张图的提示词：

```text
Translate the visible text in this image into {目标语言}. Keep everything else identical:
same positions, same font size relationships, same colours, same line breaks, same images and product.
Replace the text exactly as follows:
"{原文 1}" → "{译文 1}"
"{原文 2}" → "{译文 2}"
Translated text must fit naturally in the original text areas; adjust letter spacing minimally if needed,
never reflow or resize design elements. Correct diacritics and punctuation, no leftover {原语言} text.
```

- 译文按电商语境写自然的说法，不逐字直译，长度尽量和原文接近。
- 同一套图出多种语言：每种语言一组任务，`name` 加语言后缀（如 `main-02-id`）。
- 结果逐张核对拼写和是否有原语言残留。

## 六、换品套版（用自己的旧图做新商品）

```text
Replace the product in image 2 with the product from image 1.
Only the product changes; background, lighting, composition, text placement, props and camera angle stay exactly as in image 2.
The new product's shape, proportions, colour, packaging, logo and label text come ONLY from image 1;
scale it naturally to fit the scene's perspective and contact shadows.
Seamless composite, no artifacts at product boundaries.
```

- 每项 `images` 顺序：`["新商品图", "旧图"]`。
- 旧图上的文字如果描述的是旧商品，要一起改掉（写进提示词）或删除。
- **只用用户自己拥有或已授权的图片**。别人的爆款图只能借鉴版式思路后重新设计。

## 七、局部修改（保留区域 + 修改区域）

```text
Masked regional edit. {PRODUCT IDENTITY LOCK}
Preserve exactly: {保留区域，如 product body, logo and label}.
Modify only: {修改区域，如 the hand model / the background prop / extend the canvas to the right}.
Change: {修改内容}. Seamless inpainting, no visible boundary between preserved and edited regions, matching lighting.
```

适合：换手模保留商品、修瓶盖反光、扩展画布补背景。

## 来源

- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/batch-background-swap`
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/edit-bg-swap.json`、`edit-recolor.json`、`edit-seasonal.json`、`edit-localization.json`、`edit-mask.json`、`bulk-product-swap.json`、`bulk-translate.json`
