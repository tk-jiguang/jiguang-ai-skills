---
name: jiguang-selling-point-storyboard
description: "卖点分镜表：把商品卖点拆成 15–60 秒带货短视频的逐镜分镜（时间、画面、台词、字幕、花字、运镜、素材来源），输出人看的 Markdown 表 + 能直接渲染的 storyboard.json，缺的镜头素材用极光 AI 一次批量生成（先报总价）。Use when the user wants a storyboard, 分镜, 分镜脚本, 脚本, shot list, 带货视频脚本, 卖点视频, 主图视频脚本, video script from selling points, or needs to plan a product video before generating or editing."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 卖点分镜表 · Selling-Point Storyboard

从「卖点清单」到「能渲染的分镜」：一份给人看的 Markdown 表，一份给机器跑的 `storyboard.json`（交给 `jiguang-video-assemble` 出片）。缺图、缺镜头时，用极光 AI 批量补齐。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-selling-point-storyboard/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-selling-point-storyboard 按 ./photos 里的图做一条 15 秒 TikTok 分镜，并输出 storyboard.json
这个筋膜枪 3 个卖点，写一条 30 秒英文带货分镜，缺的镜头用极光生成
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品与真实卖点 | 是 | 3 个最好，最多 5 个；数据、认证、价格只能用用户给的 |
| 时长 | 否 | 15s（种草 / 主图视频）· 30s（标准带货）· 60s（测评讲解），默认 15s |
| 现有素材 | 否 | 商品图、场景图、实拍视频的文件名 |
| 平台与画幅 | 否 | 默认 TikTok Shop 9:16；主图视频常用 1:1 / 3:4 |
| 配音语言与音色 | 否 | 默认中文；出海写英文等 |

## 结构公式

| 时长 | 结构（镜数） |
| --- | --- |
| 15s | 钩子(1) → 产品亮相(1) → 卖点×2–3(2–3) → 行动号召(1)，共 5–6 镜 |
| 30s | 钩子 → 痛点放大 → 产品亮相 → 卖点×3（每个「说 + 证明」）→ 使用场景 → 行动号召，8–10 镜 |
| 60s | 钩子 → 真实使用经历（只限真人出镜 / 配音；AI 人物改成「常见困扰」）→ 开箱 → 卖点×3–4 演示 → 对比 → 缺点 / 适合谁 → 行动号召，14–18 镜 |

规则：**一镜一信息**；每个卖点都要配证明画面（演示、细节、对比），光说不演不算卖点。

证明镜头的边界：AI 生成的演示画面只能**示意用户已经实测过的结论**（例如用户测过保冰 12 小时，才能做「早上装冰、晚上还在」的示意镜头），并在画面或描述里注明是示意；没测过的效果不做证明镜头，也不写进口播。

## 步骤

1. **排卖点**：按「用户最在意 × 画面最好证明」排序，最强的放第 2–3 镜。
2. **第 1 镜写钩子**：可先用 `jiguang-hook-3s-script` 出 6–10 版再挑。
3. **逐镜写**：时间、画面（用哪张素材 / 要拍或生成什么）、台词（每镜 ≤2 句，中文约 4.5 字/秒）、字幕（关键词 `**加粗**`）、花字（可选）、运镜、**素材来源**（已有 / 极光出图 / 极光出视频 / 实拍 TODO）。
4. **核时长**：台词字数 ÷ 4.5 ≈ 秒数（英文按 2.5 词/秒）。超了删台词，不要把语速提到 +20% 以上。
5. **补素材**（扣积分，先报价）：把「极光出图 / 极光出视频」的镜头写成 `jobs.json`，预览总价，用户同意后批量生成并下载，再把文件路径填回 `storyboard.json`。见下文。
6. **输出**：Markdown 分镜表 + `storyboard.json`，交给 `jiguang-video-assemble` 渲染（可先 `--tts none` 看节奏）。

## 分镜表模板

| # | 时间 | 画面 / 素材 | 素材来源 | 台词（配音） | 字幕（**高亮**） | 花字 | 运镜 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0–3s | 户外手拿杯，杯壁挂水珠 | 极光出图 | 夏天带冰水出门，不到中午就变温了？ | 冰水不到中午就**变温**了？ | 冰水撑不到中午？ | punch |
| 2 | 3–5s | white.jpg 白底亮相 | 已有 | 换这只保温杯试试。 | 换这只保温杯试试 | — | zoom_in |
| 3 | 5–9s | 冰块落入杯中 | 极光出视频（首帧 white.jpg） | 早上装满冰块，到晚上还在。 | 早上装冰|晚上**还在** | — | — |
| … | | | | | | | |

## storyboard.json 模板

字段与 `jiguang-video-assemble` 的 `assemble.py` 一致，素材路径相对于 `storyboard.json` 所在目录：

```json
{
  "voice": "zh-CN-YunxiNeural", "rate": "+10%", "bgm": "auto", "tag": "品牌名 · 型号",
  "shots": [
    {"image": "assets/hook.png", "motion": "punch", "line": "钩子台词", "sub": "钩子**关键词**", "title": "花字"},
    {"image": "assets/white.jpg", "motion": "zoom_in", "line": "产品亮相台词"},
    {"video": "clips/proof-1.mp4", "start": 0, "line": "卖点一演示台词", "sub": "卖点一|**证明**"},
    {"image": "assets/detail.jpg", "motion": "pan_down", "fit": "blur", "line": "卖点二台词"},
    {"image": "assets/end-card.png", "min": 3.0, "line": "行动号召台词", "sub": "", "cta": "点击下方小黄车 ›"}
  ]
}
```

| 字段 | 说明 |
| --- | --- |
| `image` / `video`（+`start`） | 素材；视频从 `start` 秒开始截本镜时长 |
| `line` | 配音文本；镜头时长按配音自动算 |
| `sub` | 字幕（默认同 `line`），`""` 不出字幕，`**词**` 高亮，`|` 分段 |
| `title` / `cta` | 花字 / 行动号召按钮 |
| `motion` | `zoom_in` `zoom_out` `pan_left` `pan_right` `pan_up` `pan_down` `punch` `static` |
| `fit` | `auto` / `cover` / `blur`（非 9:16 素材用模糊填充） |
| `transition` | 到下一镜的转场：`fade` `slideleft` `slideup` `circleopen` … |
| `min` / `duration` / `pad` | 最短时长 / 固定时长 / 句后留白（秒） |

注意：`assemble.py` 会去掉视频片段自带的声音，统一用配音 + BGM。如果某段极光生成的视频自带口播要保留，就别用配音合成那段，见 `jiguang-video-assemble`。

## 用极光 AI 补素材

1. **查模型**（不扣费）：图片 `python3 scripts/jiguang.py models --type image`，视频 `--type video`。图片选支持参考图的；视频看时长、比例、参考图数量和 `mode`（有首帧模式的用 `first-frame`）。
2. **每个镜头写提示词**：
   - 出图：`{场景} + {商品，与参考图完全一致} + {动作/状态} + {光线} + {画幅} 构图，不出现文字和 Logo`
   - 出视频（图生视频）：只写**变化**——`{动作} + {运镜} + {光线}，商品形状、颜色、Logo 与参考图一致，不生成文字`。详见 `jiguang-image-to-video`。
3. **写 jobs.json**，一镜一项，`name` 用镜号方便回填：

   ```json
   [
     {"name": "s01-hook", "model": "<图片模型 id>", "prompt": "户外阳光下，一只手握着与参考图完全一致的保温杯……竖版 9:16，不出现文字",
      "images": ["./photos/white.jpg"], "params": {"aspect_ratio": "9:16"}},
     {"name": "s03-proof", "model": "<视频模型 id>", "prompt": "冰块从上方落入杯中，溅起细小水花，镜头缓慢推近，明亮棚拍光；商品形状、颜色、Logo 与参考图一致，不生成文字",
      "images": ["./photos/white.jpg"], "params": {"duration": 5, "aspect_ratio": "9:16"}}
   ]
   ```

   视频模型有 `mode` 参数时在 `params` 里写上（例如 `"mode": "first-frame"`）。`images` 本地路径相对于 jobs.json 所在目录；带 `--download` 时会在下载目录写 `manifest.json`（名称 → 本地文件），按它回填 storyboard.json。
4. **预览总价 → 确认 → 生成**：

   ```bash
   python3 scripts/jiguang.py batch jobs.json                                    # 预览：每项模型、积分、合计
   python3 scripts/jiguang.py batch jobs.json --yes --wait --download assets/gen  # 用户同意后
   ```

   命令最后会列出每项保存的文件（文件名以 `name` 开头，扩展名按结果而定），把路径填回对应镜头的 `image` / `video`。
5. 视频镜头的时长要不小于该镜配音时长；不够就设该镜 `min`、或生成更长一档。

## 调用极光 AI

| 做什么 | 命令行（本目录 `scripts/jiguang.py`） | MCP 工具（已配置 `ai-media` 时） |
| --- | --- | --- |
| 检查 Key | `python3 scripts/jiguang.py check` | `list_image_models` |
| 查模型 | `python3 scripts/jiguang.py models --type image` / `--type video` | `list_image_models` / `list_video_models` |
| 看参数 | `python3 scripts/jiguang.py model <id>` | 同上返回里看 |
| 报价 | `python3 scripts/jiguang.py quote --model <id> --param duration=5 --param aspect_ratio=9:16` | 按 `pricing.rules` 算 |
| 批量生成 | `python3 scripts/jiguang.py batch jobs.json [--yes --wait --download assets/gen]` | 逐个 `create_image_generation` / `create_video_generation` |
| 单个镜头 | `python3 scripts/jiguang.py generate --model <id> --prompt-file p.txt --image ./photos/white.jpg --param aspect_ratio=9:16 [--yes --wait --download assets/gen]` | 同上 |

- 不带 `--yes` 只预览。批量和视频一定先告诉用户数量和总价。
- 没有 Key：请用户到 <https://vi.91jiguang.com/developer> 创建，再运行 `python3 scripts/jiguang.py set-key`。
- 同样的 jobs 重跑不会重复扣费；某一项想重出，给那一项加 `"variant": 2`。

## 提示词骨架（交给大模型写分镜）

```text
你是电商短视频编导。根据以下信息写一份 {15} 秒竖屏带货分镜表。
商品：{…}；人群：{…}；平台：{TikTok Shop}
真实卖点（不得编造数据、认证、价格）：{…}
可用素材：{white.jpg, scene.jpg, …}
要求：一镜一信息；每个卖点配证明画面；台词每镜 ≤2 句，总字数 ≤{时长×4.5}；
关键词用 **加粗**；第 1 镜是钩子，最后 1 镜是行动号召；每镜标素材来源（已有 / 极光出图 / 极光出视频 / 实拍 TODO）。
先输出 Markdown 分镜表，再输出 storyboard.json（字段：image/video/start/line/sub/title/cta/motion/fit/transition/min）。
```

## 检查清单

- [ ] 第 1 镜是钩子，最后 1 镜是行动号召（`min` ≥3 秒）
- [ ] 总台词字数 ≈ 时长 × 4.5（中文）/ × 2.5 词（英文）
- [ ] 每个卖点都有证明画面；没有编造的数据、认证、价格
- [ ] 每镜素材都存在，或标了来源 / TODO
- [ ] 生成前报了总价；生成的文件已填回 `storyboard.json`
- [ ] `python3 -m json.tool storyboard.json` 通过

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 成片超时 | 删台词而不是加速；合并信息相近的镜头 |
| 卖点像念说明书 | 改成「场景 + 结果」：「放包里一下午，本子还是干的」 |
| 素材不够 | 同一张图换 `motion` / `fit` 做两镜；或用极光出场景图 |
| 字幕挡商品 | 该镜 `"fit": "blur"`，商品放上半屏 |
| 生成的视频比配音短 | 生成更长一档，或该镜改用图片 + `motion` |
| 生成的图商品变样 | 参考图换清晰白底图；提示词写「与参考图完全一致」，少描述外观 |

## 致谢

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）：`selling-point-storyboard` 的结构公式、分镜表与 storyboard.json 模板（字段对齐其 `assemble.py`）
