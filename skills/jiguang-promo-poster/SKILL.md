---
name: jiguang-promo-poster
description: "促销海报与广告图：用真实商品做大促 Banner、店铺首页横幅、TikTok/Meta 信息流广告图、小红书种草封面、社媒轮播图，按各平台尺寸出图，文案逐字准确，一次出多版做 A/B 测试。覆盖双11、黑五、圣诞、618、年货节、Prime Day、东南亚双位数大促等。用极光 AI 出图。Use when the user says 海报, 促销图, 大促海报, Banner, 横幅, 店铺装修图, 广告图, 投放素材, 信息流广告, 小红书封面, 种草封面, 轮播图, 社媒图, sale banner, promo poster, ad creative, ad image, social post, carousel, Black Friday banner, 11.11, 12.12."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 促销海报与广告图 · Promo Poster & Ad Creative

一张能投放、能挂首页的图：先定投放目标和位置，再按目标选版式、按平台调风格，文案逐字确认，一次出 2–3 版让用户挑或拿去 A/B 测试。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-promo-poster/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-promo-poster 给保温杯做 TikTok Shop 黑五广告图 3 版（9:16 和 1:1），文案：BLACK FRIDAY / UP TO 40% OFF / SHOP NOW
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品图 | ✅ | 白底主图或清晰实拍 |
| 投放位置 | ✅ | 店铺横幅 / 信息流广告 / 快拍 / 小红书封面 / 轮播……决定尺寸（见 [references/placements.md](references/placements.md)） |
| 目标 | 建议 | 促销转化 / 品牌认知 / 互动；决定版式和行动按钮强度 |
| 文案 | ✅ | 标题、副标题、按钮文字、价格/折扣；**价格和折扣只用用户确认的** |
| 活动 | 可选 | 双11、黑五、圣诞、年货节……决定配色和元素 |
| 品牌资料 | 可选 | 品牌名、色板、字体、Logo |
| 版本数 | 可选 | 默认 3 版（不同版式），方便挑选和测试 |

## 步骤

1. **定位置和尺寸**：查 [references/placements.md](references/placements.md)。极光模型的比例有 1:1、3:4、9:16、16:9、21:9 等（以 `model <id>` 为准），目标是 4:5、3:1 这类比例时，先出最接近的再裁。
2. **定目标和版式**：按目标选版式（下表），每版用不同版式，不是同一张换颜色。
3. **定文案并逐字确认**：标题、副标题、按钮、价格写成最终文字给用户确认。没确认的价格不上图，用「低至 / up to」等用户认可的说法。
4. **按平台调风格**：TikTok 要「不像广告」的原生感但信息完整；Meta/IG 精致有质感；谷歌展示广告图上不放字（见 [references/ad-rules.md](references/ad-rules.md)）。
5. **写提示词，去掉会画出假界面的词**：提示词里不写平台名、`ad`、`sponsored`、点赞按钮等，否则模型会把假的界面元素画进图里（清单见 ad-rules）。
6. **报价、出图**：多版用 `batch`，先预览总价，用户同意再 `--yes`。
7. **逐字核对、裁切**：文字错了只重出那一版；需要精确尺寸时用 `crop_to_modules.py --size 宽x高` 裁。
8. **交付**：每版一行说明（版式、适合什么场景）；提醒 AI 生成内容按平台要求标注，广告素材按平台节奏更新。

## 按目标选版式

| 目标 | 版式 | 信息顺序 | 按钮强度 |
| --- | --- | --- | --- |
| 促销转化 | 折扣主导（大数字占画面 40–50%）、商品主角 | 优惠 → 商品 → 按钮 → 品牌 | 强：Shop Now / 立即抢购 |
| 品牌认知 | 生活场景、商品主角、大字标语 | 品牌 → 情绪 → 弱按钮 | 弱：Discover / 了解更多 |
| 互动 | 对比 / 问题式、清单 | 钩子 → 画面 → 弱按钮 | 弱：你选哪个？ |
| 新品上市 | 商品主角 + 一个核心卖点 | 商品 → 卖点 → 按钮 | 中 |

版式说明：**商品主角**（商品居中占约一半，纯色或虚化背景）、**生活场景**（商品占三分之一，环境三分之二）、**人物拿商品**（人脸和商品分在两侧）、**前后对比**（左右或上下分屏）、**折扣主导**、**平铺俯拍**、**大字标语**（文字占 60–80%）、**对比 VS**。

## 提示词模板

大促横幅：

```text
Ecommerce sale banner, {ratio, e.g. 21:9 wide}.
{PRODUCT IDENTITY LOCK}
Product: {1 hero unit | 3 units, middle one larger} on {a podium | floating}, {ribbons | light rays | confetti}.
Background: {活动配色与元素}.
Text (exact, nothing else): headline "{11.11 MEGA SALE}", sub "{UP TO 50% OFF}", button "{SHOP NOW}".
Text on the {left 40%}, product on the right; all text inside the central 80% safe area.
Bold commercial style, punchy lighting, crisp. All text spelled exactly as given.
```

信息流广告（竖屏，原生感）：

```text
Vertical 9:16 product image for a short-video shopping feed, phone-shot look, natural light, real environment.
{PRODUCT IDENTITY LOCK}
A hand holding the product close to camera in {场景}; slightly imperfect framing.
Native-style text overlay (exact): "{品牌名}" "{一句卖点}" "{优惠}" "{按钮文案}".
Keep the top 14% and bottom 20% free of important content.
```

小红书封面（3:4）：

```text
Lifestyle note cover, 3:4 portrait.
{PRODUCT IDENTITY LOCK}
Layout: {大字报 | 前后对比 | 清单 | 测评 | 氛围平铺}. Scene: {bright airy flat-lay on cream linen with {props} | hand holding the product on a city street}.
Large bold Chinese headline at the top in a {rounded friendly | heavy sans} font: "{≤12 个汉字的标题}".
Smaller tag line: "{通勤 · 健身 · 露营}".
Fresh cozy aesthetic, soft natural window light, natural saturation. All Chinese text spelled exactly, no other text.
```

社媒轮播（多张）：第 1 张钩子（单独看也成立）→ 第 2 张痛点或承诺 → 第 3–6 张每张一个要点（最强的放第 6 张）→ 第 7 张行动号召（收藏 / 分享 / 评论）。整套用同一把风格锁。

## 调用极光 AI

```bash
python3 scripts/jiguang.py models --type image          # 查模型和价格（不扣费）
python3 scripts/jiguang.py batch posters.json           # 预览总价
python3 scripts/jiguang.py batch posters.json --yes --wait --download out/

# 需要精确尺寸时裁切（需要 pip install pillow）
python3 scripts/crop_to_modules.py out/banner-a.png --size 3000x600 --out out/banner-a-3000x600.jpg
```

`posters.json`（3 版不同版式）：

```json
[
  {"name": "bf-discount", "model": "<模型id>", "prompt_file": "posters/bf-discount.txt",
   "images": ["out/01-main.png"], "params": {"aspect_ratio": "9:16"}},
  {"name": "bf-hero", "model": "<模型id>", "prompt_file": "posters/bf-hero.txt",
   "images": ["out/01-main.png"], "params": {"aspect_ratio": "9:16"}},
  {"name": "bf-handheld", "model": "<模型id>", "prompt_file": "posters/bf-handheld.txt",
   "images": ["out/01-main.png"], "params": {"aspect_ratio": "9:16"}}
]
```

- 文字多的海报优先选描述里写明文字能力强的模型；中文大字也要逐字核对。
- 已配置 `ai-media` MCP 时用 `create_image_generation`（`confirmed: true`、每版固定 `idempotency_key`）→ `get_generation`。
- 同一版再出一张：jobs 那一项加 `"variant": 2`。

## 检查清单

- [ ] 尺寸 / 比例符合投放位置；重要文字在安全区内
- [ ] 每版版式不同；版式和投放目标匹配
- [ ] 所有文字（含价格、折扣）由用户确认，逐字拼对
- [ ] 无绝对化用语、无编造的评分 / 销量 / 好评截图、无竞品品牌
- [ ] 提示词里没有平台名和广告界面词；图里没有假按钮、假界面、二维码、他平台水印
- [ ] TikTok 原生感素材仍然包含品牌名、商品、卖点、行动号召
- [ ] 提醒用户：AI 生成内容按平台要求标注

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 图里出现假的点赞按钮、假界面 | 提示词删掉平台名和 `ad / sponsored / feed` 等词，改用中性描述 |
| 文字错字 | 减少字数；文字放引号；换文字能力强的模型；或出无字底图后期加字 |
| 价格写错 / 编了折扣 | 只用用户确认的数字；改成「低至 / up to」并让用户确认 |
| TikTok 素材太像硬广 | 改成手机实拍感、自然光、手持；但品牌、卖点、按钮信息不能少 |
| 横幅裁切后字被切掉 | 文字放中间 80%；按最接近目标的比例出图再裁 |
| 用户想放「好评截图」「星级评分」 | 只能用真实评价并经用户确认，不能生成假评价 |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/06-poster.webp" width="220">

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/sale-banner`（位置尺寸、活动配色、横幅模板）、`skills/xiaohongshu-cover`（封面规格与爆款版式）
- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT）：`product-shots-ad-creative`（投放目标规则、构图版式、平台风格矩阵、提示词禁用词）、`product-shots-social-post`（轮播结构）
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/poster-banner.json`、`social-media.json`、`creative-concept.json`、`sports-campaign.json` 的品类风格建议
