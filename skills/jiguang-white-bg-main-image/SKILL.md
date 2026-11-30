---
name: jiguang-white-bg-main-image
description: "白底主图：把手机随手拍或供应商图做成平台合规的白底商品主图（纯白 #FFFFFF 背景、商品占画面约 85%、不加文字水印道具），用极光 AI 出图，再用脚本自动检查白底、占比和尺寸，不合格自动修正。覆盖亚马逊、TikTok Shop、Shopee、Temu、速卖通、Walmart。Use when the user says 白底图, 白底主图, 主图, 首图, 商品主图, 亚马逊主图, main image, white background, hero image, packshot, listing main photo, Amazon main image, TikTok Shop main image."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 白底主图 · White-Background Main Image

一张商品照片进，一张能直接上架的白底主图出：先锁住商品长相，再用极光 AI 出图，最后跑脚本检查「白不白、够不够大、清不清楚」，不合格就修。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-white-bg-main-image/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-white-bg-main-image 把 ./photos/cup.jpg 做成亚马逊白底主图，检查合规后保存到 out/
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品图 | ✅ | 至少一张正面图；有侧面、Logo 特写更好。可以是本地文件或网络图片链接 |
| 目标平台 | ✅ | 亚马逊 / TikTok Shop / Shopee / Temu / 速卖通 / Walmart …，没说就按最严的亚马逊做 |
| 摆放方式 | 可选 | 正立 / 平放 / 3/4 侧前方；套装、多件装、带包装要说明 |
| 品类 | 可选 | 服装、电子、家居、美妆、食品……服装有特殊规则 |

用户没给商品图时先要图；只给文字也能出，但要说明「这是概念图，不是你的实物」。

## 步骤

1. **看图，写商品一致性锁**（必做，见下文）。看不清的尺寸、容量、材质不要猜，问用户或不写。
2. **确认平台和摆放方式**。多平台同时用时，按最严的规则做（一般是亚马逊）。
   - ⚠ AI 合成主图有平台风险：亚马逊要求主图是商品真实照片，部分平台和类目不允许完全 AI 生成的主图。优先用用户的**实拍图做「去背景、修白底、调占比」式的编辑**（提示词写明「保留原图商品，只把背景换成纯白」），出图后逐项和实物比对（颜色、Logo、接口、配件），有差异就不要用作主图，并提醒用户上传前自己核对。
3. **选模型、报价**：`models --type image` 里挑支持参考图的模型（「参考图≤N」N 大于 0），不要选标了【动图】的模型，比例选 `1:1`，分辨率有 2K 就选 2K（长边约 2000px，满足亚马逊放大查看的建议）。把模型和预计积分告诉用户。用户明确只要这一张时可以直接出。
4. **出图**：提示词写进文件，商品图用 `--image` 传。先预览，确认后加 `--yes`。
5. **检查**：`python3 scripts/check_main_image.py out/main.png`。白底或占比不过就 `--fix`，修不好再改提示词重出。
6. **交付**：图片路径 + 三行质检（商品长相 ✔/✘ · 平台规则 ✔/✘ · 文字拼写 ✔/✘），以及发布前要做的 AI 标注提醒（见「平台规则」）。

## 商品一致性锁

写一段「锁」，原样放进每一条提示词的开头，任何创意要求都不能改它：

```text
PRODUCT IDENTITY LOCK (do not change):
- Shape & proportions: <如 tall cylinder, rounded shoulders, slim neck>
- Colour & finish: <如 matte sage green body, natural bamboo lid>
- Logo & printed text: <准确拼写、位置、颜色，如 white "AURA" wordmark on upper body>
- Parts & details: <盖子、提手、按键、接口、缝线、标签、随附配件>
- Must NOT appear: <不在包装里的配件、额外 Logo、编造的卖点>
```

只写照片里看得到或用户确认过的事实。商品本身印着的 Logo 和文字要原样保留；**不额外添加**任何 Logo、文字、角标。

## 平台规则（摘要）

详细表格见 [references/platform-main-image-rules.md](references/platform-main-image-rules.md)，平台规则常变，**以各平台官方最新要求为准**。

| 项目 | 亚马逊主图（最严） |
| --- | --- |
| 背景 | 纯白 RGB 255,255,255（#FFFFFF），不要渐变、色块、场景 |
| 商品占比 | 商品占画面 ≥85%（按最长边算），居中 |
| 内容 | 只有所售商品本身；不加文字、徽章、边框、水印、道具、不在包装里的配件 |
| 光线 | 均匀柔和的棚拍光，允许商品正下方很淡的自然接触阴影 |
| 尺寸 | 最长边 ≥1000px 才能放大查看，建议 1600–2000px；1:1 |
| 服装 | 真人模特站姿或平铺；不能用人台、衣架 |

- TikTok Shop：主图要纯白背景、正方形、每张至少 600×600（建议 800×800 以上），不加文字 / Logo / 边框 / 水印，要真实商品照片、不能用数字渲染图；AI 生成内容要按平台要求开启 AIGC 标注。以 Seller Center 当前政策为准。
- 速卖通 / Temu：纯白底、1:1；Temu 对批量相似图有重复铺货检测，同款多链接的主图要有足够差异。
- Shopee / Walmart / eBay：和亚马逊做法接近，用同一张图，按平台比例裁切即可。

## 提示词模板

```text
Ecommerce marketplace main product image.
{PRODUCT IDENTITY LOCK}
Use the reference photo(s) as the only source of the product's appearance.
Remove the original background and every object that is not the product.
Product alone, {upright | lying flat | 3/4 front view}, centered.
Pure white seamless background, #FFFFFF (RGB 255,255,255) everywhere outside the product.
Product fills about 87% of the frame (longest side), even margins on all sides.
Soft diffused studio lighting, very subtle natural contact shadow directly under the product,
razor-sharp edges, true-to-life colour and material.
No added text, no badges, no props, no reflections of a room, no watermark, no border. Square 1:1.
```

变体（替换或追加一句）：

- **带包装**：`Product box placed slightly behind and to the right, both fully visible, combined group fills 87% of the frame.`（包装必须是实际随货的）
- **多件装**：`Exactly {N} identical units arranged in a neat row, no other items.`
- **服装平铺**：`Garment laid flat, neatly arranged, front view, natural fabric texture, no hanger, no mannequin.`
- **服装隐形模特**（非亚马逊主图时）：`invisible-mannequin 3D shape, front view, neckline interior visible.`

## 调用极光 AI

```bash
# 1. 查模型（不扣费），挑支持参考图、有 1:1 的模型
python3 scripts/jiguang.py models --type image
python3 scripts/jiguang.py model <模型id>          # 看参数名和可选值

# 2. 预览报价（不加 --yes 不会扣费）
python3 scripts/jiguang.py generate --model <模型id> --prompt-file prompt.txt \
  --image ./photos/front.jpg --image ./photos/logo.jpg \
  --param aspect_ratio=1:1 --param resolution=2K

# 3. 用户确认后提交，等结果并下载
python3 scripts/jiguang.py generate --model <模型id> --prompt-file prompt.txt \
  --image ./photos/front.jpg --image ./photos/logo.jpg \
  --param aspect_ratio=1:1 --param resolution=2K \
  --yes --wait --download out/ --name main
```

- 已配置 `ai-media` MCP 时，用 `list_image_models` → `create_image_generation`（`confirmed: true`、固定 `idempotency_key`）→ `get_generation`。
- 参考图是网络链接就直接传链接，不用先下载。本地图会自动上传（单张 ≤20MB）。
- 有的模型没有 `resolution` 参数，以 `model <id>` 返回为准。
- 不满意想再出一版：同一条命令加 `--variant 2`（不加会直接返回上一次的结果，不重复扣费）。

## 检查与修正

```bash
pip install pillow numpy          # 只需一次
python3 scripts/check_main_image.py out/main.png --min-size 1600
python3 scripts/check_main_image.py out/main.png --fix out/main-fixed.png
```

| 指标 | 含义 | 合格线 |
| --- | --- | --- |
| `white_background` | 画面最外圈 2% 有多少像素接近纯白 | ≥0.98 |
| `exact_ffffff` | 背景里正好是 #FFFFFF 的比例（参考） | 建议 ≥0.95 |
| `coverage` | 商品外框最长边 ÷ 图片边长 | ≥0.85（`--min-coverage` 可改） |
| `size` | 图片最长边像素 | ≥1000，建议 ≥1600 |

`--fix` 会把接近白色的背景改成纯白，并重新裁切/补边到商品约占 87% 的正方形。修完再跑一次检查。

## 检查清单

- [ ] 每条提示词都带商品一致性锁；商品形状、颜色、Logo 与原图一致
- [ ] 背景纯白、无渐变无阴影块；商品居中、占比 ≥85%
- [ ] 没有额外文字、Logo、徽章、边框、水印、道具、不随货的配件
- [ ] 服装主图没有人台、衣架
- [ ] `check_main_image.py` 全部 PASS（或已 `--fix` 后复检通过）
- [ ] 提醒用户：发布到 TikTok Shop 等平台时按要求开启 AI 生成内容标注

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 背景偏灰、偏米白 | `--fix`；或提示词强调 `#FFFFFF everywhere outside the product`，换一个模型重出 |
| 商品太小 / 被裁掉 | `--fix` 自动重裁；或改成 `fills about 87% of the frame, fully visible` |
| Logo、标签文字变形或拼错 | 多给一张 Logo 特写参考图；锁里写准确拼写；换描述里写着细节/文字能力强的模型 |
| 出现了原图里的桌面、手、杂物 | 提示词加 `remove every object that is not the product`；重出 |
| 阴影太重像脏边 | 改成 `very subtle contact shadow only directly under the product` |
| 商品颜色和实物不一样 | 锁里写颜色名和色值，追加 `match the reference colour exactly` |
| 用户要的是场景图 / 卖点图 | 换用 `jiguang-lifestyle-scene` 或 `jiguang-main-image-set` |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/input-blender.webp" width="240"> → <img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/01-white-main.webp" width="240">

左：手机随手拍；右：极光出的白底主图，`check_main_image.py` 检查通过（白底 100%、商品占 91.6%）。

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT）：`product-shots-main-image` 的主图九条硬规则、图片规格
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`amazon-white-background` 的商品一致性锁、提示词模板；`check_main_image.py` 原样收录
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`platform-constraints.md` 的多平台主图规范与 AI 标注提醒
