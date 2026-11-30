# 第三方声明 · Third-Party Notices

本仓库（jiguang-ai-skills，MIT © 2026 TK极光）参考、改编或原样收录了以下开源项目的内容。它们都以 MIT 许可发布，允许修改和再分发，条件是保留版权声明和许可声明。各项目的版权声明如下，MIT 许可全文附在文末。

This repository adapts or includes material from the MIT-licensed projects below. Their copyright notices are reproduced here and the MIT license text is included at the end.

## 原样收录的脚本 · Scripts included unmodified

以下脚本除文件开头增加两行来源说明外未做修改：

| 文件 | 来源 | 版权 |
| --- | --- | --- |
| `scripts/assemble.py`、`make_subs.py`、`make_bgm.py`、`tts_edge.py`、`make_cards.py`、`preview.py`、`export_platform.py`、`cover_ab.py`、`live_clip.py` | [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills) | Copyright (c) 2026 xianyu110 |
| `scripts/check_main_image.py`、`stitch_long_image.py`、`make_grid.py`、`crop_to_modules.py` | [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills) | Copyright (c) 2026 xianyu110 |

`scripts/jiguang.py`、`scripts/audit_images.py` 是本仓库自己写的代码（`audit_images.py` 的规则数值整理自下文列出的项目，未复制代码）。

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
| `jiguang-benchmark-accounts` | JuneYaooo/social-account-doctor `SKILL.md`、`references/commerce-metrics.md`、`product-video-framework.md`、`commerce-workflow.md`；jiazhangan44-web/duibiao-chaijie-zhushou `SKILL.md`（find→crack→adapt→compose）；m11dh/self-media-workflow-skill `01-competitor-analysis`、`02-topic-scoring`、`05-comment-insight-analysis`、`07-gap-analysis`。去掉了 TikHub / MediaCrawler 抓取，数据只用用户提供的 |
| `jiguang-ugc-video-ad` | TheMattBerman/scrollclaw `SKILL.md`、`_system`、`persona`、`first-frame`、`animate`、`b-roll`、`assemble`、`score`；HiAPIAI/awesome-ai-video-workflows `workflows/05-ugc-product-video-ad.md`；rediumvex/ai-video-generator-claude `skills/07-before-after`、`skills/08-testimonial-story`（评价只能用真实的） |
| `jiguang-video-prompt-craft` | rediumvex/ai-video-generator-claude `skills/01-viral-hook`、`06-luxury-aesthetic`、`07-before-after`；11Yuxuanyang/seedance-viral-forge `shared/SEEDANCE_BASELINE.md`、`skills/通用场景`、`跳舞`、`热梗`（去掉了影射真人的写法）；xianyu110/ecommerce-video-skills `skills/multi-model-shot-prompts` |
| `jiguang-live-commerce` | xianyu110/ecommerce-video-skills `skills/live-stream-clips` 与 `scripts/live_clip.py`；along-ai-tech/ecommerce-design-skill-pack `skills/02_文案与卖点策划/直播带货脚本工作台`、`skills/04_营销图与Banner/电商直播贴片生成器`（去掉了主播形象生成，真实品牌换成占位符） |
| `jiguang-competitor-main-image` | elangan1997-cmyk/ecommerce-main-image-skill `skill.md`、`prompts/03–05、07、08、10–13`、`templates/`；along-ai-tech/ecommerce-design-skill-pack `skills/01_品牌与视觉定位/竞品详情页视觉拆解`。不自动爬竞品 |
| `jiguang-listing-qa` | forest-USTC/ecommerce-visual-planning-skill `references/compliance-rules.md`、`SKILL.md`（五维自审、来源分级）；Gayaya999/ecommerce-detail-page-generator `references/platform-profiles.json`、`SKILL.md`；along-ai-tech `06_质检与交付/详情页转化医生·先诊断再开方`、`图片处理专家`；dlazy-ai/ecommerce-skills `shared/references/platform-specs.md`、`docs/pipelines.md`（只参考口径，未复制代码）；motiful/product-shots 主图规格整理；xianyu110/ecommerce-image-skills `check_main_image.py` |
| `jiguang-brand-visual-system` | along-ai-tech `01_品牌与视觉定位/视觉风格系统生成器`；AgriciDaniel/claude-ads `skills/ads-dna`；dlazy-ai/ecommerce-skills `shared/references/brand-schema.md`；buluslan/gpt-image2-ecommerce `references/campaign-style-lock.md` |
| `jiguang-ad-creative-test` | AgriciDaniel/claude-ads `skills/ads-creative`、`ads-test`、`ads-tiktok`、`ads-generate`、`ads-photoshoot`、`ads/references/copy-frameworks.md`、`tiktok-creative-specs.md`；dlazy-ai/ecommerce-skills `skills/fission-pattern`、`docs/pipelines.md`；xianyu110/ecommerce-image-skills `make_grid.py` |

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
- JuneYaooo/social-account-doctor — Copyright (c) 2026 JuneYaooo — MIT
- jiazhangan44-web/duibiao-chaijie-zhushou — Copyright (c) 2026 JuneYaooo — MIT
- m11dh/self-media-workflow-skill — Copyright (c) 2026 Liu Yan — MIT
- TheMattBerman/scrollclaw — Copyright (c) 2026 Matt Berman / Emerald Digital — MIT
- HiAPIAI/awesome-ai-video-workflows — Copyright (c) 2026 HiAPIAI — MIT
- rediumvex/ai-video-generator-claude — Copyright (c) 2026 Roman Knox — MIT
- 11Yuxuanyang/seedance-viral-forge — Copyright (c) 2026 Yuxuanyang — MIT
- along-ai-tech/ecommerce-design-skill-pack — Copyright (c) 2026 wuzhilong0811 — MIT
- elangan1997-cmyk/ecommerce-main-image-skill — Copyright (c) 2026 elangan1997-cmyk — MIT
- forest-USTC/ecommerce-visual-planning-skill — Copyright (c) 2026 ecommerce-visual-planning contributors — MIT
- Gayaya999/ecommerce-detail-page-generator — Copyright (c) 2026 Better call Even — MIT
- dlazy-ai/ecommerce-skills — Copyright (c) 2026 dlazy — MIT
- AgriciDaniel/claude-ads — Copyright (c) 2026 Daniel Agrici (AgriciDaniel) — MIT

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
