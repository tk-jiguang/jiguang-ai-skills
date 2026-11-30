---
name: jiguang-batch-image-edit
description: "批量改图：对一整个文件夹的商品图批量换背景（白底/场景/渐变/节日）、SKU 换色、节日氛围化、按目标市场本地化、把图里文字翻译成其他语言（保持版式）、把自己旧图的版式换成新商品，商品本身保持不变。先试跑 2 张、预览总价，再用极光 AI 批量处理并按文件名保存。Use when the user says 批量换背景, 换背景, 批量白底, 换色, SKU 换色, 颜色变体, 节日版, 圣诞版, 本地化, 图片翻译, 翻译图片文字, 多语言主图, 换品, 套版, batch edit, background swap, recolor, colorway, localization, translate image text, product swap."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 批量改图 · Batch Image Edit

几十张图一次改完：先写好「只改什么、绝对不改什么」，拿 2 张试跑给用户看，满意了再看总价批量跑，结果按原文件名存好。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-batch-image-edit/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-batch-image-edit 把 ./photos 里 30 张商品图全部换成纯白背景，存到 out/white/
用 jiguang-batch-image-edit 把这款鞋做出黑、白、藏蓝三个颜色版本
用 jiguang-batch-image-edit 把这套英文主图上的文字翻译成印尼语，版式不变
```

## 支持的改法

| 改法 | 只改什么 | 一定不改 |
| --- | --- | --- |
| 换背景 | 背景（纯白 / 场景 / 渐变 / 节日） | 商品形状、颜色、Logo、标签文字、商品自身反光 |
| SKU 换色 | 指定部位的颜色（写颜色名 + 色值） | 材质质感、Logo 颜色、五金/拉链/鞋底等指定部位、背景、构图 |
| 节日化 | 环境道具和光线氛围 | 商品外观（不能把商品染成节日色） |
| 本地化 | 人物、环境、审美、文字语言 | 商品外观 |
| 图片翻译 | 图上文字的语言 | 位置、字号关系、颜色、换行、其他所有元素 |
| 换品套版 | 把旧图里的商品换成新商品 | 构图、背景、光线、文字位置、道具、机位 |

每种的提示词模板见 [references/edit-templates.md](references/edit-templates.md)。

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 原图 | ✅ | 一个文件夹或一组图片（jpg / png / webp，单张 ≤20MB） |
| 改法与目标 | ✅ | 新背景描述 / 目标颜色（名称 + 色值）/ 节日 / 目标市场 / 目标语言 |
| 不能变的部位 | 建议 | Logo、拉链、鞋底、瓶盖……写清楚 |
| 新商品图 | 换品时 ✅ | 新商品的清晰图（作为第 1 张参考图） |
| 输出比例 | 可选 | 默认跟原图接近 |

## 步骤

1. **看图，写「改 / 不改」清单**：先看几张原图，写出商品一致性锁（形状、颜色、Logo 和文字、部件）+ 本次只改什么 + 必须保持的部位。
2. **选模板，写提示词**：从 edit-templates 选模板填好，存成 `edit-prompt.txt`。换色时颜色写成 `{colour}` 占位符。
3. **选模型**：`models --type image` 挑支持参考图的模型；要保留 Logo、小字的编辑，优先选描述里写明细节/文字能力强的模型；用 `model <id>` 看它支持哪些比例。
4. **生成 jobs.json**：用下面的脚本一键把文件夹变成任务列表（每张图 × 每个颜色一项）。
5. **试跑 2 张**：只取前 2 项预览价格 → 用户确认 → 提交 → 给用户看结果。不满意就改提示词再试，**不要直接跑全量**。
6. **全量预览总价**：`batch jobs.json` 不加 `--yes`，把张数和总积分告诉用户，用户同意再 `--yes`。
7. **抽查**：每一批至少抽查几张，重点看商品边缘、Logo、文字；不合格的单独重做（那一项加 `variant`）。
8. **交付**：输出文件夹 + 张数 + 失败清单（失败的积分自动退回）。

## 把文件夹变成 jobs.json

```bash
python3 - <<'EOF'
import json, pathlib
SRC = pathlib.Path("photos")                      # 原图文件夹
PROMPT = pathlib.Path("edit-prompt.txt").read_text(encoding="utf-8")
MODEL = "<models 里选的模型id>"
VARIANTS = [None]                                 # 换色时写 ["Navy Blue (#1F2A44)", "Coral (#FF6F61)"]，提示词里用 {colour}
RATIOS = {"1:1": 1.0, "3:4": 0.75, "4:3": 4 / 3, "9:16": 9 / 16, "16:9": 16 / 9, "2:3": 2 / 3, "3:2": 1.5}  # 只留模型支持的比例

def ratio_of(path):
    try:
        from PIL import Image                     # 装了 pillow 就按原图比例选最接近的
        w, h = Image.open(path).size
        return min(RATIOS, key=lambda k: abs(RATIOS[k] - w / h))
    except Exception:
        return "1:1"

jobs = []
for p in sorted(SRC.iterdir()):
    if p.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
        continue
    for v in VARIANTS:
        tag = "" if v is None else "-" + "".join(c for c in v.split("(")[0] if c.isalnum())
        jobs.append({"name": p.stem + tag, "model": MODEL,
                     "prompt": PROMPT.replace("{colour}", v) if v else PROMPT,
                     "images": [str(p)], "params": {"aspect_ratio": ratio_of(p)}})
pathlib.Path("jobs.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")
pathlib.Path("jobs-pilot.json").write_text(json.dumps(jobs[:2], ensure_ascii=False, indent=2), encoding="utf-8")
print(len(jobs), "个任务写入 jobs.json；前 2 个写入 jobs-pilot.json 用来试跑")
EOF
```

- **换品套版**：每项 `images` 写成 `["新商品图", "旧图"]`（新商品放第 1 张），提示词用换品模板。
- **图片翻译**：每张图的文字不一样，要逐张写提示词（先把每张图上的原文和译文列成表给用户确认），再手动写进 jobs.json。
- 模型需要分辨率参数时，在 `params` 里加上（如 `"resolution": "2K"`）。

## 调用极光 AI

```bash
python3 scripts/jiguang.py models --type image
python3 scripts/jiguang.py model <模型id>                      # 看支持的比例和参数

# 试跑 2 张
python3 scripts/jiguang.py batch jobs-pilot.json                # 预览价格
python3 scripts/jiguang.py batch jobs-pilot.json --yes --wait --download out/pilot/

# 全量
python3 scripts/jiguang.py batch jobs.json                      # 预览张数和总价
python3 scripts/jiguang.py batch jobs.json --yes --wait --download out/edited/
```

- 下载的文件名 = 每项的 `name`（原文件名 + 颜色后缀），方便对回原图。
- 中途断了直接重跑同一条命令：同样的任务不会重复扣费，已完成的直接返回结果。
- 某张要重做：把那一项单独放进新文件、加 `"variant": 2` 再提交。
- 已配置 `ai-media` MCP 时，逐张 `create_image_generation`（`confirmed: true`、每张固定 `idempotency_key`）→ `get_generation`。
- 只有 1 张图时直接用 `generate`（参考 `jiguang-white-bg-main-image` 的命令）。

## 检查清单

- [ ] 「只改什么 / 不改什么」写清楚；商品一致性锁放进提示词
- [ ] 先试跑 2 张并经用户确认，才跑全量
- [ ] 全量前已告诉用户张数和总积分，用户同意
- [ ] 抽查：商品边缘无白边光晕、Logo 没被改色、文字没变形
- [ ] 换色给了颜色名 + 色值，且指定部位保持原色
- [ ] 翻译稿逐张经用户确认；输出里没有残留原语言
- [ ] 换品套版只用于用户自己有权使用的图片

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 商品边缘有白边 / 光晕 | 加 `no edge halo, seamless composite`；用更清晰的原图 |
| 换背景后商品像漂浮 | 加 `soft natural contact shadow matching the light direction, matching ambient reflection` |
| 换色后质感变平、像塑料 | 写明原材质（哑光 / 亮面 / 针织）和 `material texture pattern preserved` |
| Logo 跟着变色 | 写 `logo and branding stay in their original colour`，并在「不改」清单里列出 |
| 节日化把商品也染红了 | 写 `product appearance unchanged, props are background only` |
| 翻译后字挤出框、换行乱 | 译文写短一点；写 `fit naturally in the original text areas, never resize design elements` |
| 翻译出现假字、错字 | 每张字数少一些；把译文原样写在引号里；逐张核对 |
| 原图比例被改了 | jobs 里的 `aspect_ratio` 按原图选最接近的；模型不支持的比例出图后再裁 |
| 想把竞品的爆款图换成自己的商品 | 不行（侵权）；只能借鉴版式思路，用 `jiguang-main-image-set` 重新设计 |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/01-white-main.webp" width="200"> → <img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/07-holiday-edit.webp" width="200">

同一商品换成节日场景，商品保持不变。

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/batch-background-swap` 的换背景 / 换色模板、先试跑 2 张、按文件名续跑思路（`scripts/batch_edit.py` 的流程改为极光 `batch`）
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/` 中 edit-bg-swap、edit-recolor、edit-seasonal、edit-localization、edit-mask、bulk-product-swap、bulk-translate 的模板、变体、品类建议和常见翻车修复
