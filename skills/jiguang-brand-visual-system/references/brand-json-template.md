# brand.json 模板

一份文件定义整店的视觉规范。各 skill 只读和自己有关的段落：出图读 `palette`、`photography`、`layout`、`forbid`；带字的图再读 `typography`、`copy_voice`；视频读 `video`；出人像读 `model`。

```json
{
  "version": "1.0",
  "brand": {
    "name": "DEMOBRAND",
    "tone": "clean, cool, quietly premium everyday gear",
    "positioning": "比同类贵一点、做工和细节更好的日用保温杯",
    "audience": "US women 25–35, office + gym",
    "markets": ["US"]
  },
  "palette": {
    "primary":   [{"hex": "#FFFFFF", "use": "background"}, {"hex": "#F3F5F7", "use": "surface"}],
    "secondary": [{"hex": "#2B3138", "use": "text"}],
    "accent":    {"hex": "#3A7BD5", "use": "icons, tags, CTA"},
    "contrast_note": "正文用 #2B3138 压在浅底上；不在照片上直接放细字"
  },
  "typography": {
    "heading": "geometric sans-serif, bold (e.g. Inter Bold)",
    "body": "geometric sans-serif, regular",
    "cjk": "Noto Sans SC / Source Han Sans",
    "fallback": "Helvetica, Arial",
    "style": "短句、大字号、不超过两行"
  },
  "photography": {
    "visual_direction": "commercial product photography",
    "background": "soft light gray studio gradient (#F3F5F7 to #E6EAEE)",
    "lighting": "soft diffused daylight from top-left, gentle falloff",
    "color_temperature": "cool-neutral, ~5800K",
    "camera": "eye-level to slightly high, 50–85mm look",
    "crop": "product 55–70% of frame, no edge crop",
    "product_presentation": "front 3/4 angle"
  },
  "layout": {
    "grid": "rule of thirds",
    "whitespace": "generous; keep one clean text zone ≥25%",
    "text_position": "left or top",
    "icon_style": "thin-line, 2px stroke, monochrome accent"
  },
  "model": {
    "description": "diverse, natural makeup, athleisure or office casual",
    "reference": null,
    "note": "只用 AI 虚拟人或有授权的真人；不模仿明星"
  },
  "copy_voice": {
    "tone": "直接、口语、讲具体场景",
    "do": ["用具体场景代替形容词", "数字只写有依据的"],
    "dont": ["绝对化用语", "夸张感叹号", "贬低同行"],
    "banned_words": ["最", "第一", "100%", "best", "No.1", "guaranteed"]
  },
  "video": {
    "pace": "快切，每镜 1.5–3 秒",
    "transitions": "硬切为主，少量滑动",
    "caption_style": "白字黑描边，关键词用 accent 色高亮",
    "music_mood": "轻快、干净",
    "voice": "女声，自然口语"
  },
  "forbid": ["no text or watermark unless the slot allows text", "no oversaturated colors",
             "no other brands or logos", "no fake certification marks"],
  "exceptions": {
    "white_background_main_image": "背景纯白 #FFFFFF；光线方向和商品角度仍按 photography"
  },
  "market_overrides": {
    "JP": {"photography": {"crop": "more whitespace"}, "model": {"description": "local faces"}}
  },
  "sources": {
    "observed": ["logo.png 主色 #3A7BD5", "包装为哑光白 + 蓝色细线"],
    "inferred_confirmed": ["偏高端（用户已确认）"],
    "undefined": ["文化引用：无明确要求"]
  }
}
```

## 由 brand.json 生成风格锁

风格锁字段和 `jiguang-main-image-set` 的套图风格锁一致，逐字放在每张图提示词开头：

```text
[CAMPAIGN LOCK — campaign_id: glacio-us-202612]
Visual direction: commercial product photography
Color palette: primary #FFFFFF (background), #F3F5F7 (surface), #2B3138 (text); accent #3A7BD5
Color temperature: cool-neutral, ~5800K
Typography: headings geometric sans-serif bold; body geometric sans-serif regular; CJK Noto Sans SC
Background: soft light gray studio gradient (#F3F5F7 to #E6EAEE)
Lighting: soft diffused daylight from top-left, gentle falloff
Layout: rule of thirds, one clean text zone ≥25%, text left or top
Icon style: thin-line, 2px stroke, monochrome accent
Product presentation: front 3/4 angle, product 55–70% of frame, no edge crop
LOCKED across entire set: palette, typography, background hue, lighting direction, icon style, product angle
[/CAMPAIGN LOCK]
```

白底首图：把 `Background` 换成 `pure white #FFFFFF, no shadow block`，其余照旧。

## 来源

- [dlazy-ai/ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills)（MIT，Copyright (c) 2026 dlazy）：`shared/references/brand-schema.md` 分段结构与「哪个环节读哪几段」
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/campaign-style-lock.md` 风格锁字段
- 示例品牌 DEMOBRAND（示例） 为虚构
