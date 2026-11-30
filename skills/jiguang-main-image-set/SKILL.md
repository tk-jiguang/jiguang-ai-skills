---
name: jiguang-main-image-set
description: "主图套图：给一个商品策划并生成整套 Listing 图（1 张白底首图 + 4–8 张副图：卖点图、场景图、细节图、尺寸图、对比图、包装/配件图），先补资料、定风格、逐张写好文案和画面让用户确认，再用极光 AI 批量出图，整套风格统一、商品不走样。Use when the user says 套图, 主图套图, 五图, 六图, 七图, 副图, 整套主图, 轮播图, listing images, image set, carousel images, secondary images, 亚马逊套图, TikTok Shop 主图, Shopee 主图, 一套商品图."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 主图套图 · Listing Image Set

一个商品，一整套能直接上架的图：先弄清楚卖什么、卖给谁、平台要求什么，再把每张图「回答买家哪个问题、写什么字、拍什么画面」定下来，用户确认后才扣费批量出图。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-main-image-set/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-main-image-set 给 ./photos 里的保温杯做一套亚马逊 7 张主图，英文文案
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品图 | ✅ | 至少一张；不同角度少于 3 个时，要引导补图（见步骤 1） |
| 平台 | ✅ | 亚马逊 / TikTok Shop / Shopee / Temu / 淘宝 / 独立站……没说必须问，不要猜 |
| 商品资料 | 建议 | 正式名称、规格（尺寸/容量/型号）、单件还是套装、包含哪些配件 |
| 卖点与用途 | 建议 | 最想突出的卖点、给谁用、在什么场景用；只用用户确认的事实 |
| 价格活动 | 可选 | 真实售价、活动、赠品；没有就不写，亚马逊副图一般不放价格 |
| 风格参考图 | 建议 | 一张喜欢的商品图即可，同行的图也行（只借感觉，不照搬） |
| 文案语言 | 可选 | 默认按目标市场（美国站=自然美式英语） |
| 张数 | 可选 | 没说就按下文「套图规模」推荐 |

## 步骤

1. **一轮补资料（最多 5 组问题，写在普通聊天里）**：先用一两句说出你从图里看到了什么，再只问缺的、会影响画面和文案的：平台、商品与规格、卖点与用途、价格活动、风格参考图。可辨认的商品角度少于 3 个时，在同一组里建议补哪 2–3 个角度（优先能证明用户想突出的卖点的角度）。用户说「没有资料，按图做」也可以继续，但平台没回答就等。问法见 [references/intake-and-style.md](references/intake-and-style.md)。
2. **定风格（单独确认）**：有风格参考图就分析它的配色、背景、光影、排版；没有参考图，按本品给 3 个有实质区别的方向让用户选；用户明确说「风格你来定」才自己定一个并说明理由。风格确认前不要展开整套方案。
3. **建风格锁**：把确认的风格写成一段「套图风格锁」（10 个字段），整套每张图原样放在提示词开头。模板见 [references/style-lock.md](references/style-lock.md)。
4. **策划每张图**：第 1 张固定是白底首图（无文字）；其余按品类和购买驱动力选题，每张回答一个不同的买家问题。选题表和规则见 [references/slot-planning.md](references/slot-planning.md)。没有依据的题目不做（没尺寸就不做尺寸图、没对比依据就不做对比图）。
5. **展示完整方案，等用户回复「确认生成」**：用下面这张表，把每张图上的全部文字都写出来。用户要改就改完重新展示、重新确认。

   | 图 | 回答买家什么问题 | 上图文案（目标语言，全部） | 中文释义 | 场景、动作与构图 |
   | --- | --- | --- | --- | --- |
   | 1 白底首图 | 这是什么 | 无 | 无 | 纯白底、商品居中约 85% |
   | 2 卖点图 | … | … | … | … |

6. **先出首图**：用 `jiguang-white-bg-main-image` 的做法出白底首图并检查。首图是整套的「锚点」，后面每张都拿它当参考图。
7. **报价并批量出副图**：写 `jobs.json`（每张一项，参考图 = 首图链接 + 原商品图），先预览总价，用户同意再 `--yes`。
8. **自检**：商品颜色、材质、Logo 在每张图里是否一致；字是否拼对、手机上看不看得清；风格是否统一；有没有编造的数据。只重做不合格的那几张（同一张再出一版用 `variant`）。
9. **交付**：按顺序命名的图片 + 每张一行说明 + 发布提醒（AI 标注、Temu 重复铺货等）。

## 套图规模

| 用户说 | 建议交付 |
| --- | --- |
| 「做一套」没说几张 | 7 张：白底首图 + 场景 + 卖点 + 细节 + 对比 + 尺寸规格 + 包装/配件 |
| 「3 张」 | 白底首图 + 场景 + 卖点 |
| 「5 张」 | 白底首图 + 场景 + 卖点 + 对比 + 包装/配件 |
| 「6 张」 | 白底首图 + 5 张按品类选（见 slot-planning） |
| 「多颜色」 | 1 张基准色首图 + 每个颜色一张同角度变体（只改颜色材质） |

不要为了凑数硬塞：没有依据的图会拉低整套质量。

## 一致性四条

1. **首图先出**，它定下商品的角度、光线、占比。
2. **每张副图都把首图当参考图**（`images` 第 1 张放首图链接，再放原商品图）。
3. **每张提示词都写**：`Match product color, material, logo and details from the reference images exactly.`
4. **风格统一**：背景语言、色板、字体、图标风格整套一致；每张只允许改「画面目的、商品动作、景别构图、短文案」四项。

## 文案规则

- 首图没有任何营销文字。副图每张一个短标题（约 3–7 个词）+ 少量说明，手机上能看清（标题约占画面高度 7% 以上，正文不小于 3.5%，对比度足够）。
- 只写用户确认过的卖点和数字；不写「第一、最好、100%」等绝对化用语；不编造认证、销量、评分、测试数据；不画没有证书的认证标志。
- 对比图不点名竞品，用「普通款 / 旧款」中性灰处理。
- 提示词里把上图文字用英文双引号原样写出，并加 `Spell all text exactly as given; no other text.`
- 换语言时整套重写文案，不直译口号、不堆关键词。

## 调用极光 AI

```bash
# 1. 查模型和价格（不扣费）：选支持参考图的模型；有大量文字的卖点图/尺寸图，优先选描述里写明文字或细节能力强的模型
python3 scripts/jiguang.py models --type image

# 2. 出白底首图（做法同 jiguang-white-bg-main-image），记下返回的图片链接
python3 scripts/jiguang.py generate --model <模型id> --prompt-file prompts/01-main.txt \
  --image ./photos/front.jpg --param aspect_ratio=1:1 --param resolution=2K \
  --yes --wait --download out/ --name 01-main
python3 scripts/check_main_image.py out/01-main.png        # 白底、占比、尺寸检查（需 pip install pillow numpy）；不合格加 --fix 修正

# 3. 预览副图总价（不加 --yes 不扣费）
python3 scripts/jiguang.py batch jobs.json
# 4. 用户确认数量和总价后提交
python3 scripts/jiguang.py batch jobs.json --yes --wait --download out/
```

`jobs.json` 示例（每项 `name / model / prompt / images / params`，可选 `variant`）：

```json
[
  {
    "name": "02-scene",
    "model": "<模型id>",
    "prompt": "[CAMPAIGN LOCK — campaign_id: cup-us-2026]\n...\n[/CAMPAIGN LOCK]\n{商品一致性锁}\nLifestyle scene: ...\nMatch product color, material, logo and details from the reference images exactly.",
    "images": ["<首图链接>", "./photos/front.jpg"],
    "params": {"aspect_ratio": "1:1", "resolution": "2K"}
  },
  {
    "name": "03-benefits",
    "model": "<模型id>",
    "prompt": "...Headline (exact): \"Cold for 24 Hours\" ... Spell all text exactly as given; no other text.",
    "images": ["<首图链接>", "./photos/front.jpg"],
    "params": {"aspect_ratio": "1:1", "resolution": "2K"}
  }
]
```

- 提示词很长时也可以每项写 `"prompt_file": "prompts/02-scene.txt"` 代替 `prompt`。
- 已配置 `ai-media` MCP 时，逐张调用 `create_image_generation`（`confirmed: true`、每张固定的 `idempotency_key`）再 `get_generation`。
- 同一批重新提交不会重复扣费；只想重做某一张，把那一项加 `"variant": 2` 后单独放进新的 jobs 文件。
- 副图比例：亚马逊、TikTok Shop、Shopee、Temu 用 1:1（TikTok Shop 每张至少 600×600、最多 9 张）；淘宝主图 1:1（800×800 以上）；参数名以 `model <id>` 为准。首图（主图）在 TikTok Shop 同样要纯白底、无文字，卖点文字只放副图。

## 检查清单

- [ ] 平台已确认；补资料最多一轮 5 组，没有编造缺失的规格
- [ ] 风格已由用户确认（或用户明确委托），风格锁逐字出现在每张提示词开头
- [ ] 方案表展示了每张图的全部上图文字和中文释义，用户已回复确认
- [ ] 首图先出且通过白底检查；每张副图都以首图为参考图
- [ ] 每张回答不同的买家问题，没有连续三张相似摆拍或特写
- [ ] 文字拼写逐字核对、手机可读；无绝对化用语、无编造数据、无他人品牌
- [ ] 提醒用户按平台要求开启 AI 生成内容标注；Temu 同款多链接注意差异化

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 副图里商品颜色/形状和首图不一样 | 首图链接放在 `images` 第一位；提示词加一致性句子；减少「换材质」类描述 |
| 整套看着不像一个品牌 | 检查每张是否逐字带了同一段风格锁；不要在单张里改背景色、字体、光线方向 |
| 卖点图文字错字、乱码 | 文字写进英文双引号、减少字数；换文字能力强的模型；实在不行出无字底图，文字后期加 |
| 尺寸图数字错 | 逐个放大核对；数字多时只画关键尺寸，表格用 `jiguang-detail-page` 的尺码表做法 |
| 用户嫌方案太长 | 方案表保留，每格写短；但「确认生成」这一步不能省 |
| 只有一张商品图 | 靠距离、裁切、场景变化做差异；不要画看不到的背面、接口、内部结构 |
| 亚马逊 A+ 详情页 | 换用 `jiguang-detail-page` |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/showcase-listing-set.webp" width="640">

整套提示词（含风格锁）：[2-listing-set.jobs.json](https://github.com/tk-jiguang/jiguang-ai-skills/blob/main/examples/demo-blender/2-listing-set.jobs.json)

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [yhhgongzuo/Main-Image-Design](https://github.com/yhhgongzuo/Main-Image-Design)（MIT，Copyright (c) 2026 ninemouth）：一轮补资料、补角度引导、风格单独确认、六图选题与「确认生成」流程（`references/intake-and-style.md`、`references/six-image-planning.md`）
- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT）：副图七种类型、品类→副图组合、多图一致性四条规则（`product-shots-main-image/references/secondary-images.md`、`consistency-rules.md`）
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：转化漏斗槽位、购买驱动力编排、套图风格锁十字段（`references/funnel-set.md`、`references/campaign-style-lock.md`）
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：卖点图可读性标准（`skills/selling-point-infographic`）
