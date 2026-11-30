---
name: jiguang-detail-page
description: "详情页与 A+：给商品策划并生成整套详情页图片——亚马逊 A+ 模块图（按模块精确裁切尺寸）或淘宝/抖店/拼多多/TikTok Shop 的 750 宽详情长图（分屏生成后拼接切片），含卖点信息图、尺寸规格图、使用步骤、对比图、参数表，整套风格统一。用极光 AI 出图，本地脚本裁切和拼长图。Use when the user says 详情页, 详情图, 详情长图, A+, A+ 页面, A+ content, 品牌内容, 卖点图, 信息图, 尺寸图, 尺码表, 参数图, 规格图, 对比图, infographic, size chart, detail page, PDP images, EBC, Brand Content."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 详情页与 A+ · Detail Page & A+ Content

把「为什么值得买」讲完整：先列模块/分屏方案让用户确认，再用同一把风格锁逐屏出图，最后按平台尺寸裁切或拼成长图。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-detail-page/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-detail-page 给这款保温杯做一套亚马逊 A+（5 个模块，英文），图用 out/01-main.png
用 jiguang-detail-page 做一张抖店 750 宽详情长图，8 屏，中文
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品图 | ✅ | 白底主图最好（做整套的锚点），再加实拍、细节图 |
| 平台 | ✅ | 亚马逊 A+ / 淘宝天猫 / 抖店 / 拼多多 / 京东 / TikTok Shop 详情 / 独立站 |
| 卖点与资料 | ✅ | 用户确认的卖点、尺寸、容量、材质、包含物、使用方法；**图上的数字只能来自这里** |
| 品牌资料 | 可选 | 品牌色、字体、Logo、品牌故事 |
| 文案语言 | 可选 | 默认按目标市场 |
| 风格 | 可选 | 已有主图套图的风格锁就沿用 |

## 步骤

1. **确认平台和格式**：亚马逊走「A+ 模块」分支；国内电商和 TikTok Shop 详情走「750 宽长图」分支。
2. **列方案让用户确认**：A+ 默认 5 个模块，长图默认 8 屏（见 [references/aplus-modules.md](references/aplus-modules.md) 和 [references/infographic-templates.md](references/infographic-templates.md)）。每屏写：目的、画面、**全部上图文字（原文 + 中文释义）**。缺资料的屏不做（没有尺寸就不做尺寸屏）。
3. **建风格锁**：配色（色值）、光线、背景、字体、版式、情绪，整套逐字放在每条提示词开头（写法见 `jiguang-main-image-set` 的风格锁）。
4. **选模型、报价**：`models --type image` 挑支持参考图的模型；文字多的屏优先选描述里写明文字/细节能力强的模型。按屏数报总价，用户确认。
5. **批量出图**：每屏一项写进 `jobs.json`，参考图 = 白底主图（+ 细节图）。先预览总价，再 `--yes`。
6. **裁切 / 拼接**：A+ 用 `crop_to_modules.py` 裁到精确尺寸；长图用 `stitch_long_image.py` 拼成 750 宽并自动切片。
7. **逐字核对**：放大检查每个字、每个数字；错了只重出那一屏，或出无字底图后期加字。
8. **交付**：裁好的模块图 / 长图 + 切片 + 每屏一行说明；提醒 A+ 的图上文字也要写进替代文本（Alt text）。

## 两个分支

### A. 亚马逊 A+ 模块

1. 默认 5 模块故事：① 品牌承诺头图 → ② 三个核心卖点 → ③ 场景横幅 → ④ 四个细节 → ⑤ 对比表（只对比自家产品线）。品牌注册卖家要做 8 模块高级版时见 references。
2. 按模块比例出图（横幅用 21:9 或 16:9，标准模块用 3:2 或 16:9，方块用 1:1），再裁到精确像素：

   ```bash
   python3 scripts/crop_to_modules.py out/a1-header.png --module header      # 970x600
   python3 scripts/crop_to_modules.py out/a2-tile-1.png --module tile300     # 300x300
   python3 scripts/crop_to_modules.py out/a5-premium.png --size 1464x600 --out out/a5-premium.jpg
   ```

3. A+ 规则：每张 ≤2MB，JPG/PNG；**不放价格、促销、物流承诺、竞品名称**；重要内容放在中间 90%（手机端会裁掉外圈约 5%）。

### B. 750 宽详情长图（淘宝 / 天猫 / 抖店 / 拼多多 / 京东手机端 / TikTok Shop 详情）

1. 默认 8 屏：首屏（商品 + 核心承诺）→ 痛点到解决 → 卖点 ×3（一屏一个）→ 使用场景 → 细节材质 → 参数与售后（规格表、包含物、保障）。
2. 每屏按 3:4 竖图出（会缩到 750 宽），文件名按顺序编号（`screen-01`、`screen-02`……，脚本按文件名排序拼接）。
3. 拼接并切片：

   ```bash
   pip install pillow
   python3 scripts/stitch_long_image.py out/screen-*.png --width 750 --out out/detail-750.jpg
   # 同时生成 out/detail-750-slices/（每片高 ≤1546px，方便上传）
   ```

4. 国内广告法：不用「最、第一、国家级、绝对」等；保温时长、食品级等说法必须能证明。

## 提示词模板

```text
{STYLE LOCK}
{PRODUCT IDENTITY LOCK}
{Amazon A+ module image, {模块名}, final size {W}×{H} px | Product detail page screen {n}/{total}, portrait 3:4}.
Purpose: {这一屏要讲的事}. Composition: product {left third | centre}, {场景/图表/图标}, leave {right 40% | top band} for text.
Text (exact, nothing else): headline "{标题}", subtitle "{副标题}"{, bullets "{…}", "{…}"}.
Large, bold, high-contrast sans-serif text readable on a phone; all critical content inside the central 90%.
Match product color, material, logo and details from the reference images exactly. Spell all text exactly as given.
```

卖点信息图、尺寸图、对比图、步骤图的版式和模板见 [references/infographic-templates.md](references/infographic-templates.md)。

## 调用极光 AI

```bash
python3 scripts/jiguang.py models --type image           # 查模型和价格（不扣费）
python3 scripts/jiguang.py batch detail.json             # 预览总价
python3 scripts/jiguang.py batch detail.json --yes --wait --download out/
```

`detail.json`（每屏一项）：

```json
[
  {"name": "screen-01", "model": "<模型id>", "prompt_file": "screens/01-hero.txt",
   "images": ["out/01-main.png"], "params": {"aspect_ratio": "3:4", "resolution": "2K"}},
  {"name": "screen-02", "model": "<模型id>", "prompt_file": "screens/02-pain.txt",
   "images": ["out/01-main.png"], "params": {"aspect_ratio": "3:4", "resolution": "2K"}}
]
```

- 下载文件名就是 `name`，按 `screen-01…` 编号，拼长图时顺序就对。
- 模型的比例选项以 `model <id>` 为准；没有正好的比例就选最接近的，再用 `crop_to_modules.py --size 宽x高` 裁。
- 已配置 `ai-media` MCP 时逐屏 `create_image_generation`（`confirmed: true`、每屏固定 `idempotency_key`）→ `get_generation`。
- 单屏重出：那一项加 `"variant": 2` 单独提交。

## 检查清单

- [ ] 方案（每屏目的 + 全部上图文字 + 中文释义）已经用户确认
- [ ] 风格锁逐字出现在每屏提示词开头；整套配色、字体、图标风格一致
- [ ] 每个数字、尺寸、参数来自用户资料；没有编造认证、销量、评分、测试数据
- [ ] A+ 没有价格、促销、物流承诺、竞品名称；重要内容在中间 90%
- [ ] 文字逐字核对、手机上看得清；国内长图无广告法禁用词
- [ ] A+ 已裁到精确像素且 ≤2MB；长图 750 宽并已切片

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 文字错字、串行、假字 | 每屏字数减少；文字写进英文双引号；英文可用全大写短句；还不行就出无字底图，文字用设计工具加 |
| 尺寸表/参数表数字错 | 表格是模型最难画的：只画关键数字，或把表格做成 HTML/SVG 后期合成；每个数字放大核对 |
| 模块之间风格跳 | 检查风格锁是否逐字一致；同一批一起出 |
| 裁切后重要内容被切掉 | 提示词写 `all critical content inside the central 90%`，并按目标比例最接近的比例出图 |
| 长图顺序乱了 | 文件名用 `screen-01`、`screen-02` 两位编号（脚本按文件名排序） |
| 对比图点名了竞品 | 改成「普通款 / 旧款」，中性灰处理 |
| 用户要主图轮播图 | 换用 `jiguang-main-image-set` |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/03-benefits.webp" width="200"> <img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/05-size.webp" width="200"> <img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/08-aplus-banner.webp" width="340">

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT）：`product-shots-detail-page` 的 8 模块故事线、安全区规则、跨模块一致性（`references/aplus-modules.md`、`aplus-specifications.md`）
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/amazon-a-plus`（模块尺寸、5 模块方案）、`skills/taobao-detail-long-image`（8 屏方案、750 宽规格）、`skills/selling-point-infographic`（版式与可读性）、`skills/size-chart`（尺寸图模板）；`crop_to_modules.py`、`stitch_long_image.py` 原样收录
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/` 中 a-plus-modules、infographic、size-spec、comparison-chart、before-after 的品类建议与常见翻车
