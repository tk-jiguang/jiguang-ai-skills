---
name: jiguang-lifestyle-scene
description: "场景图：把真实商品放进可信的使用场景或氛围场景（厨房、浴室、书桌、户外、健身房、卧室、节日、平铺、微距、奢华氛围），商品外观保持不变，用极光 AI 出图，可一次出多个场景。用于 Listing 副图、详情页、广告和社媒。Use when the user says 场景图, 生活场景图, 使用场景, 氛围图, 平铺图, 微距细节图, 节日场景, 礼盒场景, lifestyle image, in-use photo, context shot, flat lay, detail macro, mood shot."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 场景图 · Lifestyle Scene

让买家看到「谁、在哪、怎么用它」：把用户的真实商品放进一个可信的场景，商品是画面主角，长相一点不变。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-lifestyle-scene/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-lifestyle-scene 给这款保温杯出 3 张场景图：通勤、健身房、露营，1:1，美国市场
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品图 | ✅ | 白底图或实拍图都行，越清楚越好；有白底主图优先用白底主图 |
| 场景 | 可选 | 没说就按品类推荐 2–3 个（见场景库） |
| 用途 | 可选 | 亚马逊副图 / 详情页 / 广告 / 社媒，决定比例 |
| 目标人群与市场 | 可选 | 决定人物、环境和道具（美国家庭、东南亚年轻人……） |
| 风格 | 可选 | 清爽极简 / 温馨 / 户外自然 / 高级奢华；整套图已有风格锁就沿用 |

## 步骤

1. **写商品一致性锁**：形状比例、颜色材质、Logo 和文字（准确拼写与位置）、部件细节、不能出现的东西。原样放进每条提示词。
2. **定场景**：每个场景用一句话讲清「谁、在哪、什么时候、在干什么」。从 [references/scene-library.md](references/scene-library.md) 按品类挑，跟用户确认要几个场景。
3. **选比例和模型**：比例按用途（下表）；`models --type image` 挑支持参考图的模型。报价告诉用户。
4. **出图**：1 张用 `generate`，多张用 `batch`（先预览总价）。
5. **自检**：商品长相是否一致、比例尺寸是否合理（拿参照物比）、阴影方向是否和环境光一致、有没有多出来的文字和 Logo。只重做不合格的。
6. **交付**：图片 + 每张一句场景说明；有 AI 人物时提醒按平台要求开启 AI 生成内容标注。

## 比例怎么选

| 用途 | 比例 | 说明 |
| --- | --- | --- |
| 亚马逊 / TikTok Shop / Shopee 副图 | 1:1 | 文字少，商品是主角 |
| 独立站商品页 | 1:1 或 3:4 | 要 4:5 时先出 3:4 再裁，四周留 10% 余量 |
| 淘宝主图 / 详情 | 1:1（详情页里会缩到 750 宽） | |
| 社媒信息流 | 3:4（裁成 4:5）或 1:1 | |
| 快拍 / 竖屏广告 | 9:16 | 上下各留约 14% 不放重要内容（会被界面挡住） |
| 横幅 | 16:9 / 21:9 | |

模型支持的比例以 `model <id>` 返回为准。

## 提示词模板

```text
Lifestyle product photo for an ecommerce listing.
{PRODUCT IDENTITY LOCK}
Use the reference image(s) as the only source of the product's appearance; keep shape, colour, logo and text identical.
Scene: {一句话故事：who / where / when / doing what}. Setting: {场景库里的场景种子}.
{可选人物：a {age} {region} {persona}'s hand reaching for / using the product, face out of frame}
The product is the clear hero: sharp focus, about {35–55}% of the frame, realistic scale next to {参照物}.
Props: {2–4 个与场景相关的道具}, all secondary and out of focus.
Lighting: {soft window light | golden-hour backlight | warm lamp}, natural shadows matching the scene's light direction,
matching ambient reflections on the product, no edge halo.
Photorealistic editorial lifestyle photography, {mood: calm minimal | warm cozy | vibrant | premium}.
No added text, no extra logos, no other brands. Aspect ratio {1:1 | 3:4 | 9:16}.
```

写好场景图的几个要点：

- **一句话讲故事**，比堆形容词有用。
- **给一个参照物**（手、杯子、笔记本、门把手）让大小可信。
- **道具 2–4 个**，都要退到后面；商品在画面三分线或中心。
- **光线跟场景走**：窗边就是窗光，户外黄昏就是逆光，阴影方向要一致，不然商品像「贴上去的」。
- **人物只露手或背影**最稳；要露脸就用 AI 虚拟人，不能像任何真实的人。

## 调用极光 AI

```bash
# 查模型（不扣费）
python3 scripts/jiguang.py models --type image

# 单张：先预览，确认后加 --yes
python3 scripts/jiguang.py generate --model <模型id> --prompt-file scene-commute.txt \
  --image out/01-main.png --param aspect_ratio=1:1 --param resolution=2K
python3 scripts/jiguang.py generate --model <模型id> --prompt-file scene-commute.txt \
  --image out/01-main.png --param aspect_ratio=1:1 --param resolution=2K \
  --yes --wait --download out/ --name scene-commute

# 多个场景：写 jobs.json，先看总价，再 --yes
python3 scripts/jiguang.py batch scenes.json
python3 scripts/jiguang.py batch scenes.json --yes --wait --download out/
```

`scenes.json`：

```json
[
  {"name": "scene-commute", "model": "<模型id>", "prompt_file": "scene-commute.txt",
   "images": ["out/01-main.png"], "params": {"aspect_ratio": "1:1", "resolution": "2K"}},
  {"name": "scene-gym", "model": "<模型id>", "prompt_file": "scene-gym.txt",
   "images": ["out/01-main.png"], "params": {"aspect_ratio": "1:1", "resolution": "2K"}}
]
```

- 参考图可以是本地文件（自动上传）或网络链接（直接用）。商品有 Logo 特写图时一起传。
- 已配置 `ai-media` MCP 时用 `create_image_generation`（`confirmed: true`、固定 `idempotency_key`）→ `get_generation`。
- 同一个场景想再出一版：`generate` 加 `--variant 2`，或在 jobs 那一项加 `"variant": 2`。

## 检查清单

- [ ] 每条提示词都带商品一致性锁；商品形状、颜色、Logo 和参考图一致
- [ ] 一句话就能说清这张图的场景故事；道具不超过 4 个、不抢主角
- [ ] 商品大小合理（有参照物）；阴影和反光方向与环境光一致，没有白边光晕
- [ ] 没有多余文字、他人品牌、可识别的真人
- [ ] 比例符合用途；竖屏图重要内容避开上下界面区域
- [ ] 有 AI 人物时，提醒用户按平台要求开启 AI 生成内容标注

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 商品像贴上去的、漂浮 | 加 `natural contact shadow matching the light direction, matching ambient reflections`；换成和场景一致的光线 |
| 商品边缘有白边 / 光晕 | 加 `no edge halo, clean natural edges`；用白底主图做参考图 |
| 商品被改了颜色或形状 | 锁里写颜色名和色值；减少「换材质、换颜色」类词；参考图放白底主图 |
| 商品太小 / 被道具抢戏 | 写明占比 `about 45% of the frame`；道具减到 2 个，写 `props out of focus` |
| 手部畸形 | 去掉手部动作，或让手只在画面边缘出现 |
| 节日道具盖过商品 | 写 `product remains the focal point, props are background only`；节日元素不要染到商品上 |
| 画面太「AI 感」、太完美 | 加真实质感描述（自然光、轻微杂乱、真实皮肤纹理）；但不能把 AI 图说成真实买家实拍 |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/02-scene.webp" width="240"> <img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/04-detail.webp" width="240">

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/lifestyle-scene` 的场景库、提示词模板和平台比例
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/` 中 lifestyle-scene、flat-lay、detail-macro、luxury-atmospherics、gift-set、seasonal-campaign、edit-seasonal 的场景变体、品类建议和常见翻车修复
