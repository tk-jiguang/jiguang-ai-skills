---
name: jiguang-model-try-on
description: "模特上身与多角度：把平铺、挂拍或人台拍的服装/鞋包/首饰图，生成 AI 模特上身图和同一模特同一身衣服的多角度套图（正面、3/4、侧面、背面、细节、走动、坐姿），面料颜色印花 Logo 不变、模特长相发型整套一致，可拼九宫格；也能出商品本身的多角度套图。用极光 AI 出图。Use when the user says 模特图, 上身图, 试穿, 换模特, 模特多角度, 九宫格, 多角度图, 多视角套图, 隐形模特, on-model, try-on, virtual try-on, lookbook, multi-angle, 360 view, angle set, ghost mannequin."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 模特上身与多角度 · Model Try-On & Multi-Angle

从一张平铺图到一整组「像同一天、同一个模特拍的」上身图：先锁衣服，再锁模特，先出一张定妆照，再批量出其余角度。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-model-try-on/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-model-try-on 把 ./photos/dress-flat.jpg 做成美国站模特图：正面、侧面、背面、细节、走动 5 张，再拼一张九宫格
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 服装 / 配饰图 | ✅ | 平铺、挂拍或人台图；有背面、细节（领口、面料、五金）更好。**看不到的面不要让模型猜** |
| 模特要求 | 建议 | 性别、年龄段、地区/肤色、身材、发型、搭配（下装、鞋）；卖多个尺码时建议至少两种身材 |
| 模特参考图 | 可选 | 只能用 AI 生成的模特或用户有肖像授权的图；**不能用明星、网红或任何不认识的真人照片** |
| 姿势 / 场景参考 | 可选 | 只借姿势、构图和光线 |
| 平台与用途 | 建议 | 决定比例（下表） |
| 张数与角度 | 可选 | 默认 5 张：正面全身、3/4、侧面、背面、细节 |

## 步骤

1. **写服装一致性锁**：颜色（写颜色名，能给色值更好）、面料质感、版型、领口、袖型、下摆、印花/图案、Logo 文字和位置、辅料（拉链、纽扣、绳带）。见 [references/identity-anchors.md](references/identity-anchors.md)。
2. **定模特**：有模特参考图就从图里提取身份锚点（发色、发型结构、肤色与特征、眼睛、脸型、配饰）；没有就按用户要求写一段模特描述。两者都整套原样复用。
3. **定风格锁**：背景（浅灰棚拍 / 白底 / 街景 / 咖啡馆）、光线、相机、调色，整套逐字复用。
4. **定镜头表**：按用途从镜头表挑角度，每个镜头写清裁切边界（例如「到大腿中部，不出现膝盖」）。
5. **先出定妆照（正面全身）**，给用户看衣服和模特对不对。确认后它就是后面所有镜头的参考图。
6. **批量出其余角度**：`jobs.json` 里每个镜头的参考图 = 定妆照 + 原服装图（背面镜头加背面服装图）。先预览总价，用户同意再 `--yes`。
7. **自检**：衣服颜色印花有没有变、模特是不是同一个人（背面和侧面最容易露馅）、发型结构有没有散、裁切有没有越界、手指和身体比例是否自然。只重做不合格的。
8. **可选拼九宫格**：`python3 scripts/make_grid.py out/*.png --cols 3 --out out/grid.png`。
9. **交付**：图片 + 质检三行（衣服 ✔/✘ · 模特一致 ✔/✘ · 平台规格 ✔/✘），并提醒：AI 模特图发布时按平台要求开启 AI 生成内容标注。

## 比例

| 平台 | 比例 | 说明 |
| --- | --- | --- |
| 亚马逊服装 | 1:1 或接近 5:6 的竖图（可先出 3:4 再裁） | 主图：真人模特站姿或平铺，浅灰/白底；不能用人台、衣架 |
| 淘宝 / 天猫 | 3:4（750×1000） | |
| Shopee / TikTok Shop | 1:1 或 3:4 | |
| Lookbook / 社媒 | 3:4（裁 4:5）、9:16 | |

## 镜头表（默认从这里挑）

| # | 镜头 | 裁切边界 | 用途 |
| --- | --- | --- | --- |
| 1 | 正面全身，自然站立（定妆照） | 头顶到脚，完整可见 | 主图、定妆 |
| 2 | 3/4 侧前方，单手插兜或自然垂手 | 头顶到大腿中部，不出现膝盖以下 | 版型 |
| 3 | 正侧面 | 头顶到脚 | 侧面轮廓、厚度 |
| 4 | 背面，看得到发型 | 头顶到臀线 | 背部设计 |
| 5 | 半身细节（领口/面料/五金） | 下巴到腰 | 做工 |
| 6 | 走动抓拍 | 全身 | 动态垂感 |
| 7 | 坐姿 | 全身或膝上 | 面料褶皱、舒适感 |
| 8 | 配饰/面料特写 | 局部微距 | 材质 |
| 9 | 场景搭配（街景/咖啡馆） | 全身或 3/4 | 穿搭氛围 |

商品本身（不带模特）的多角度套图：正面 → 45° 前侧 → 侧面 → 背面 → 俯视 → 细节微距，可选包装+商品、手持比例、配件平铺。每张都写 `Show only what is physically on this side of the product; do not move logos or text to faces where they don't exist.`

## 提示词模板

```text
On-model ecommerce photo, shot {N}/{total}: {镜头描述}.
GARMENT IDENTITY LOCK: {服装一致性锁}. Keep the garment 100% faithful: do not change colour, pattern, print, logo, length or fit.
MODEL IDENTITY: {模特身份锚点 / 模特描述}. Same person as the reference model image, {HAIRSTYLE} intact, no loose hair, no reinterpretation.
STYLE LOCK: {背景、光线、相机、调色，整套逐字相同}.
Framing: {裁切边界，如 framed from top of head to mid-thigh; knees, lower legs and feet are NOT in frame}.
Pose: {姿势}. Realistic fabric folds and drape, natural body proportions, anatomically correct hands.
{有姿势参考时：Copy pose and framing from the pose reference only; take the garment only from the garment image.}
Catalogue photography, photorealistic. No text, no watermark.
```

变体：

- **隐形模特（ghost mannequin）**：`invisible mannequin creating a natural 3D body shape, natural shoulder slope, neckline interior visible, clean white or soft gray background, three-point studio lighting.`
- **首饰特写**：耳/颈/手局部裁切，微距镜头感，皮肤纹理自然。
- **尺码对比**：同一套衣服穿在 S 和 XL 两个模特身上并排；两人都要按锚点描述。

## 调用极光 AI

```bash
python3 scripts/jiguang.py models --type image       # 挑支持多张参考图的模型（不扣费）

# 1. 定妆照：先预览，确认后加 --yes
python3 scripts/jiguang.py generate --model <模型id> --prompt-file shots/01-front.txt \
  --image ./photos/dress-front.jpg --image ./photos/dress-detail.jpg \
  --param aspect_ratio=3:4 --param resolution=2K \
  --yes --wait --download out/ --name 01-front

# 2. 其余角度：jobs.json 里参考图 = 定妆照 + 服装图；先看总价再 --yes
python3 scripts/jiguang.py batch shots.json
python3 scripts/jiguang.py batch shots.json --yes --wait --download out/

# 3. 拼九宫格（需要 pip install pillow）
python3 scripts/make_grid.py out/01-front.png out/02-three-quarter.png out/03-side.png \
  out/04-back.png out/05-detail.png out/06-walk.png --cols 3 --cell 800 --gap 16 --out out/grid.png
```

`shots.json`：

```json
[
  {"name": "02-three-quarter", "model": "<模型id>", "prompt_file": "shots/02-three-quarter.txt",
   "images": ["out/01-front.png", "./photos/dress-front.jpg"], "params": {"aspect_ratio": "3:4", "resolution": "2K"}},
  {"name": "04-back", "model": "<模型id>", "prompt_file": "shots/04-back.txt",
   "images": ["out/01-front.png", "./photos/dress-back.jpg"], "params": {"aspect_ratio": "3:4", "resolution": "2K"}}
]
```

- `make_grid.py` 会把每张图居中裁成正方形格子；竖图想保留全身，可以先单独交付原图，九宫格只做预览。
- 已配置 `ai-media` MCP 时用 `create_image_generation`（`confirmed: true`、固定 `idempotency_key`）→ `get_generation`。
- 某一张想重出：jobs 里那一项加 `"variant": 2` 再单独提交。

## 检查清单

- [ ] 模特是 AI 虚拟人或用户有授权的人像；没有模仿明星或任何真实的人
- [ ] 服装一致性锁、模特锚点、风格锁在每张提示词里逐字相同
- [ ] 定妆照先出并经用户确认；后续镜头都以它为参考图
- [ ] 衣服颜色、印花、Logo、长度和原图一致；没有加原图没有的配饰
- [ ] 背面、侧面镜头里还是同一个人、同样发型；裁切没越界
- [ ] 身体比例自然、不性感化；手指正常
- [ ] 亚马逊服装主图没有人台、衣架；提醒用户 AI 模特图按平台要求标注

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 衣服颜色、印花变了 | 锁里写颜色名 + 色值、印花位置；参考图放清晰正面图；减少「换风格」描述 |
| 每张模特不像同一个人 | 先出定妆照再拿它当参考图；锚点逐字复用；单批提交别分好几天出 |
| 背面镜头发型散了 / 变了 | 写 `{HAIRSTYLE} intact, no loose hair, no reinterpretation`，背面镜头把发型写得更具体 |
| 背面图案是瞎编的 | 没有背面服装图就别出背面，或请用户补拍 |
| 出现了膝盖、脚（不该出现） | 裁切边界写成「到哪为止 + 哪些部位不出现」 |
| 加了原图没有的包、首饰 | 写 `no accessories unless shown in the reference`；参考里没有就不加 |
| 手指畸形 | 手插兜、自然垂下，或让手在画面边缘 |
| 用户想用某个明星或网红的脸 | 拒绝，改用 AI 虚拟模特 |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/showcase-try-on.webp" width="560">

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/model-try-on` 的服装锁、提示词与变体、伦理要求；`skills/multi-angle-set` 的商品多角度镜头表；`make_grid.py` 原样收录
- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT）：`product-shots-multi-angle` 的身份锚点变量、发型完整、配饰忠实、裁切边界、风格统一与单批生成规则
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/ghost-mannequin.json`、`try-on-virtual.json` 的变体写法；`platform-constraints.md` 的 AI 人物标注与真人肖像红线
