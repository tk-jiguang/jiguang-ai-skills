# 套图风格锁

只要一套图有 2 张以上、要看起来是同一个品牌，就建一把风格锁：10 个字段写成一段固定文本，**逐字放在每张图提示词的最前面**（放在开头比放在结尾更能压住风格漂移），后面再写这张图独有的内容。

## 十个字段

| # | 字段 | 写什么 | 示例 |
| --- | --- | --- | --- |
| 1 | Visual direction | 视觉方向，三选一，整套不混用 | `commercial product photography` / `3D render, CGI` / `editorial illustration` |
| 2 | Color palette | 主色 2–3 个 + 强调色 1 个，写色值和用途 | `primary #FFFFFF (background), #F5F5F5 (surface), #2C2C2C (text); accent #0066CC` |
| 3 | Color temperature | 冷暖 + 色温 | `neutral, ~5500K` / `warm, golden ~3200K` / `cool, ~6500K` |
| 4 | Typography | 标题 / 正文 / 强调字体 + 备选 | `headings: Inter Bold; body: Inter Regular; fallback: Helvetica, Arial, Noto Sans CJK` |
| 5 | Background | 背景类型和描述 | `soft light gray studio gradient (#F5F5F5 to #E8E8E8)` |
| 6 | Lighting | 方向 + 质感 + 强度 | `soft diffused daylight from top-left, gentle falloff, even illumination` |
| 7 | Layout | 网格、留白、对齐 | `rule of thirds, product centered-left, generous whitespace, left-aligned text` |
| 8 | Icon style | 图标风格、线宽、圆角 | `thin-line icons, 2px stroke, 4px radius, monochrome in accent color` |
| 9 | Product presentation | 角度、裁切、占比 | `front 3/4 angle, product 60–70% of frame, no edge crop` |
| 10 | LOCKED | 整套绝对不能变的东西 | `color palette, typography, background hue, lighting direction, icon style, product angle` |

写法提醒：

- 写「是什么」，不写「不是什么」（`commercial product photography` 比 `not illustration` 好）。
- 用户有品牌色、品牌字体就用用户的；没有就按品类选保守配色（科技偏冷灰蓝、家居偏暖米色、美妆偏柔和粉金、食品偏暖）。
- 线性图标和填充图标混用是套图「廉价感」的头号来源，整套只用一种。
- 白底首图是风格锁的例外：背景必须纯白，但光线方向、商品角度仍按锁来。
- 场景图背景可以从纯白换成有质感的底，只要色相和质感语言一致（都偏中性灰、都偏暖米色）就不算漂移。

## 模板

```text
[CAMPAIGN LOCK — campaign_id: <品牌或商品-市场-日期，如 cup-us-202612>]
Visual direction: <1>
Color palette: <2>
Color temperature: <3>
Typography: <4>
Background: <5>
Lighting: <6>
Layout: <7>
Icon style: <8>
Product presentation: <9>
LOCKED across entire set: <10>
[/CAMPAIGN LOCK]

<这张图独有的内容：画面目的、商品动作、景别构图、上图文字>
```

## 单张只能改这四项

| 可改 | 示例 |
| --- | --- |
| 画面目的 | 首图=识别；场景图=代入；卖点图=说明；对比图=证明 |
| 商品动作 | 静止 / 使用中 / 拆开 / 对比 |
| 景别构图 | 微距特写 / 全景场景 / 俯拍平铺 / 侧视 |
| 短文案 | "50H Battery" / "IPX7 Waterproof" |

色板、字体、背景类型、光线方向、图标风格、商品角度都属于锁，单张不能改。之后追加图（「再补一张场景图」）复用同一段锁文本。

## 按市场微调（建锁时就定好）

| 市场 | 配色倾向 | 人物 | 注意 |
| --- | --- | --- | --- |
| 美国 | 干净高对比 | 多元肤色 | 卖点直给 |
| 欧洲 | 克制、自然 | 多元 | 少堆字 |
| 东南亚 | 明亮、可加促销色 | 本地化面孔 | 可加节日元素 |
| 日本 | 留白、精致 | 本地化面孔 | 细节和工艺 |
| 中东 | 金色、奢华感 | 着装保守 | 避开猪、酒精、暴露画面；阿语从右往左排 |

## 来源

- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/campaign-style-lock.md`
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/multi-angle-set`、`skills/amazon-a-plus` 的 set lock / style lock 写法
