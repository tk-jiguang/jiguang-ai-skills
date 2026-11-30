# 第三方声明 · Third-Party Notices

本仓库（jiguang-ai-skills，MIT © 2026 TK极光）参考、改编或原样收录了以下开源项目的内容。它们都以 MIT 许可发布，允许修改和再分发，条件是保留版权声明和许可声明。各项目的版权声明如下，MIT 许可全文附在文末。

This repository adapts or includes material from the MIT-licensed projects below. Their copyright notices are reproduced here and the MIT license text is included at the end.

## 原样收录的脚本 · Scripts included unmodified

以下脚本除文件开头增加两行来源说明外未做修改：

| 文件 | 来源 | 版权 |
| --- | --- | --- |
| `scripts/assemble.py`、`make_subs.py`、`make_bgm.py`、`tts_edge.py`、`make_cards.py`、`preview.py`、`export_platform.py`、`cover_ab.py` | [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills) | Copyright (c) 2026 xianyu110 |
| `scripts/check_main_image.py`、`stitch_long_image.py`、`make_grid.py`、`crop_to_modules.py` | [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills) | Copyright (c) 2026 xianyu110 |

这些脚本也被同步复制到各 skill 的 `scripts/` 目录；每个 skill 目录都附带本仓库的 `LICENSE` 和这份声明，单独安装某个 skill 时也满足 MIT 的署名要求。`tts_edge.py` 调用的 edge-tts 库为 LGPL-3.0，需用户自行安装；FFmpeg 由用户自行安装。

## 改编的内容 · Adapted material

<!-- SKILL-SOURCES:START -->
以下 skill 的方法、结构或表格参考并改编自对应项目（文字按极光 AI 的调用方式重写，出图出视频改为调用极光 AI，去掉了原项目里的第三方服务推广）：

| Skill | 改编来源 |
| --- | --- |
| `jiguang-ai` | xianyu110/ecommerce-video-skills：「每个 skill 自带脚本」的仓库组织方式 |
| `jiguang-viral-breakdown` | xianyu110/ecommerce-video-skills `skills/viral-remake`（8 维拆解、5-beat 节拍）；sharon-laicc/viral-video-decomposer `skill/SKILL.md`、`skill/references/output-contract.md`（镜头级拉片字段、可复用 / 不可复用、生产 brief）；hongfamonvAI/hook-lab（MIT，Copyright (c) 2026 Patrick）README 的拆解思路 |
| `jiguang-viral-remake` | xianyu110/ecommerce-video-skills `skills/viral-remake`（三个复刻角度与映射规则）；wangcanyu/daihuo-fanpai `SKILL.md`（忠实复刻 / 跨类目迁移的模式划分、品牌词剥离） |
| `jiguang-hook-3s-script` | xianyu110/ecommerce-video-skills `skills/hook-3s-script`；rediumvex/viral-hooks-skill `hooks-database.md`、`SKILL.md`（钩子分类法与公式结构，改编为中文带货版 `references/hooks-library.md`） |
| `jiguang-selling-point-storyboard` | xianyu110/ecommerce-video-skills `skills/selling-point-storyboard` |
| `jiguang-image-to-video` | xianyu110/ecommerce-video-skills `skills/image-to-video-shots`、`skills/multi-model-shot-prompts`、`skills/unboxing-comparison-review` |
| `jiguang-video-assemble` | xianyu110/ecommerce-video-skills `skills/ffmpeg-auto-assemble`、`skills/ai-voiceover-edge-tts`、`skills/subtitles-and-text-effects`、`skills/multilingual-dubbing` |
| `jiguang-platform-export` | xianyu110/ecommerce-video-skills `skills/platform-spec-export`、`skills/cover-title-ab` |
| `jiguang-white-bg-main-image` | motiful/product-shots `product-shots-main-image/references/hard-constraints.md`、`image-specifications.md`；xianyu110/ecommerce-image-skills `skills/amazon-white-background`；buluslan/gpt-image2-ecommerce `references/platform-constraints.md` |
| `jiguang-main-image-set` | yhhgongzuo/Main-Image-Design `references/intake-and-style.md`、`references/six-image-planning.md`；motiful/product-shots `product-shots-main-image/references/secondary-images.md`、`consistency-rules.md`；buluslan/gpt-image2-ecommerce `references/funnel-set.md`、`references/campaign-style-lock.md`；xianyu110/ecommerce-image-skills `skills/selling-point-infographic`、`skills/multi-angle-set`、`skills/amazon-a-plus` |
| `jiguang-lifestyle-scene` | xianyu110/ecommerce-image-skills `skills/lifestyle-scene`；buluslan/gpt-image2-ecommerce `references/scenarios/` 中 lifestyle-scene、flat-lay、detail-macro、luxury-atmospherics、gift-set、seasonal-campaign、edit-seasonal |
| `jiguang-model-try-on` | xianyu110/ecommerce-image-skills `skills/model-try-on`、`skills/multi-angle-set`；motiful/product-shots `product-shots-multi-angle/SKILL.md`、`references/variables-and-workflow.md`、`references/hard-constraints.md`；buluslan/gpt-image2-ecommerce `references/scenarios/ghost-mannequin.json`、`try-on-virtual.json`、`references/platform-constraints.md` |
| `jiguang-detail-page` | motiful/product-shots `product-shots-detail-page/references/aplus-modules.md`、`aplus-specifications.md`；xianyu110/ecommerce-image-skills `skills/amazon-a-plus`、`skills/taobao-detail-long-image`、`skills/selling-point-infographic`、`skills/size-chart`；buluslan/gpt-image2-ecommerce `references/scenarios/` 中 a-plus-modules、infographic、size-spec、comparison-chart、before-after |
| `jiguang-promo-poster` | xianyu110/ecommerce-image-skills `skills/sale-banner`、`skills/xiaohongshu-cover`；motiful/product-shots `product-shots-ad-creative/references/`（platform-style-profiles、banned-words、multi-platform-output、ad-objective-rules、composition-patterns）、`product-shots-social-post/SKILL.md`、`references/carousel-framework.md`；buluslan/gpt-image2-ecommerce `references/scenarios/` 中 poster-banner、social-media、creative-concept、sports-campaign |
| `jiguang-batch-image-edit` | xianyu110/ecommerce-image-skills `skills/batch-background-swap`（只借流程，未收录 `batch_edit.py`）；buluslan/gpt-image2-ecommerce `references/scenarios/` 中 edit-bg-swap、edit-recolor、edit-seasonal、edit-localization、edit-mask、bulk-product-swap、bulk-translate |

改编时的取舍：buluslan 的「买家秀 / UGC」场景改为不生成冒充真实买家的图；「拿爆款图换品」只允许使用用户有权使用的图片。亚马逊 A+ 尺寸两个来源说法不同，统一写为「按接近比例出图、再裁到后台要求像素，以卖家后台为准」。
<!-- SKILL-SOURCES:END -->

## 版权声明 · Copyright notices

- xianyu110/ecommerce-video-skills — Copyright (c) 2026 xianyu110 — MIT
- xianyu110/ecommerce-image-skills — Copyright (c) 2026 xianyu110 — MIT
- motiful/product-shots — Copyright (c) 2026 motiful — MIT
- buluslan/gpt-image2-ecommerce — Copyright (c) 2026 Buluu@新西楼 — MIT
- sharon-laicc/viral-video-decomposer — Copyright (c) 2026 sharon-laicc — MIT
- rediumvex/viral-hooks-skill — Copyright (c) 2026 Roman Knox — MIT
- yhhgongzuo/Main-Image-Design — Copyright (c) 2026 ninemouth — MIT
- wangcanyu/daihuo-fanpai — Copyright (c) 2026 wangcanyu — MIT
- hongfamonvAI/hook-lab — Copyright (c) 2026 Patrick — MIT

## MIT License

```text
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
