---
name: jiguang-video-assemble
description: "本地成片：把极光 AI 生成的视频片段和商品图按 storyboard.json 在本机用 ffmpeg 拼成带 AI 配音（edge-tts 免费）、字幕花字、转场、BGM 自动闪避、响度标准化的 9:16 带货视频，一份分镜加 line_en 等字段就能渲染英语、东南亚语等多语言版本。Use when the user wants to assemble/edit/render a product video, 剪辑, 一键成片, 拼接视频, 加配音, 配音, 口播, 加字幕, 花字, 加背景音乐, 多语言版本, 出海配音, voice-over, TTS, subtitles, captions, BGM, Ken Burns, localize, dubbing, ffmpeg."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 本地成片 · Local Assemble

`storyboard.json` → 逐句 AI 配音 → 每镜图片推拉 / 视频裁切 → 转场 → 字幕花字 → BGM 闪避混音 → 响度标准化（约 -14 LUFS）→ `out/video.mp4` + `.srt`。全在本机跑，不扣极光积分；片段素材可以来自极光 AI（`jiguang-image-to-video`、`jiguang-viral-remake`、`jiguang-selling-point-storyboard` 的批量生成）。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供 · 剪辑脚本来自 xianyu110/ecommerce-video-skills（MIT）
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-video-assemble/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-video-assemble 把 storyboard.json 渲染成片，先出一版无配音的预览
把 out/clips 里极光生成的 4 段视频拼起来，加中文配音、字幕和背景音乐
这条视频再出一个美国英语版和印尼语版
```

## 环境

- Python 3.9+：`pip install pillow numpy edge-tts`
- ffmpeg（需带 libass 和 libx264）：`ffmpeg -filters | grep ass` 有输出才行
- 中文字体（Noto Sans CJK / 思源黑体 / 苹方 / 微软雅黑任一）；泰语等要装对应字体并用 `--font` 指定
- edge-tts 调用微软在线语音，需要能访问外网；离线时用 `--tts none` 先预览画面
- ⚠ edge-tts 是调用微软 Edge 朗读服务的非官方工具，商用授权不明确。做样片、内部预览没问题；正式投放的广告建议换成有商用授权的配音：用 `--tts none` 渲染不带配音的版本，再在剪辑软件里配上真人或商用 TTS 的配音；或者直接用视频模型自带的口播

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `storyboard.json` | 是 | 可由 `jiguang-selling-point-storyboard` 生成；素材路径相对于这个文件 |
| 素材 | 是 | 图片（≥1000px 最好）、视频片段（极光生成的 MP4 直接用） |
| 配音语言 / 音色 | 否 | 默认 `zh-CN-YunxiNeural`；音色表见 [references/voices-and-fields.md](references/voices-and-fields.md) |
| BGM | 否 | `auto`（脚本实时合成，免版权）/ 你有授权的音乐文件 / `none` |

## 快速开始

```bash
python3 scripts/assemble.py storyboard.json --tts none -o out/preview.mp4        # 离线预览（无配音，按字数估时长）
python3 scripts/assemble.py storyboard.json -o out/video.mp4                     # 正式渲染 9:16
python3 scripts/assemble.py storyboard.json --size 1080x1080 -o out/main-1x1.mp4 # 主图视频 1:1
python3 scripts/assemble.py storyboard.json --bgm music.mp3 -o out/video.mp4     # 用你有授权的音乐
```

## 步骤

1. **收素材**：极光生成的片段先下载到本地（`python3 scripts/jiguang.py status gen_… --download assets/gen`），路径写进 `storyboard.json`。
2. **检查分镜**：每镜的 `image` / `video` 文件都存在；视频镜头的时长不能超过片段本身（见「视频片段注意」）。
3. **缺结尾卡**就生成一张：

   ```bash
   python3 scripts/make_cards.py --image assets/white.jpg --name "AURA 保温杯" --points "316 不锈钢|一键开盖|车载杯架可放" --cta "点击下方小黄车" -o assets/end-card.png
   ```

4. **先预览**：`--tts none` 跑一遍看节奏和画面，再正式渲染。
5. **试听音色**：先合成 1–2 句确认音色和语速，再整条渲染：

   ```bash
   python3 scripts/tts_edge.py "夏天带冰水出门，不到中午就变温了？" --voice zh-CN-YunxiNeural --rate "+10%" -o out/try.wav
   python3 scripts/tts_edge.py --list zh-CN        # 列出可用音色
   ```

6. **正式渲染**，然后抽帧检查：`ffmpeg -ss 3 -i out/video.mp4 -frames:v 1 check.png`
7. **多语言**（可选）：见下文。
8. **交付**：成片 + `.srt`；导出各平台、做封面交给 `jiguang-platform-export`。需要 README / 分享用的 GIF：`python3 scripts/preview.py out/video.mp4 --gif out/preview.gif`。

## storyboard 字段

| 字段 | 说明 |
| --- | --- |
| 顶层 `voice` / `rate` / `pitch` | 配音音色、语速（如 `+10%`）、音调 |
| 顶层 `bgm` | `"auto"` / 音乐文件路径 / `null` |
| 顶层 `tag` | 全程左上角贴纸（品牌 / 型号） |
| `image` 或 `video`（+`start`） | 素材；视频从 `start` 秒截取本镜时长 |
| `line` | 配音文本；镜头时长 = 配音 + 0.15 秒前导 + `pad` |
| `sub` | 字幕（默认同 `line`）；`""` 不出字幕；`**词**` 高亮；`|` 分段 |
| `title` / `cta` | 花字 / 行动号召按钮 |
| `motion` | `zoom_in` `zoom_out` `pan_left` `pan_right` `pan_up` `pan_down` `punch` `static`（只对图片生效） |
| `fit` | `auto` / `cover` / `blur`（比例不合时模糊填充，商品不被裁） |
| `transition` | 进入下一镜的转场：`fade` `slideleft` `slideup` `smoothleft` `circleopen` `wipeleft` … |
| `min` / `duration` / `pad` | 最短时长 / 固定时长 / 句后留白（秒） |
| `line_xx` / `sub_xx` / `title_xx` / `cta_xx`，顶层 `tag_xx` | 多语言字段，配合 `--lang xx` |

## 视频片段注意

- **片段自带的声音会被去掉**，整条统一用配音 + BGM。极光生成的视频如果自带口播或音效、你想保留，就别把那段放进这里合成，直接用原片段，或在剪辑软件里处理。
- 镜头时长由配音决定；**视频片段比镜头短时，这一镜会提前结束、和配音错位**。处理：缩短该镜 `line`，或给该镜设 `"duration": <不超过片段秒数>`，或生成更长的片段。
- 片段比例和画布不同（例如 16:9 片段放进 9:16）时用 `"fit": "blur"`，否则会被裁满。
- `start` 可以跳过片段开头不稳定的几帧（例如 `"start": 0.5`）。

## 配音口播稿规则

- 数字写成读法：`24h` → 「二十四小时」，型号字母间加空格 `A I`；字幕 `sub` 保留原写法。
- 一句只说一件事，每句 8–20 字；逗号是换气点，句末用句号 / 问号让语调落下来。
- 去书面腔：「此款产品具有…」→「这只杯子…」。
- 品牌名读错：`line` 写谐音，`sub` 保留正确拼写。
- 语速 `+5%`～`+15%` 最像带货口播，超过 `+20%` 显得赶。

## 字幕与花字

- 每条字幕 ≤14 个汉字，超过用 `|` 拆；每条最多 1 个高亮词。
- 花字 ≤10 字，只用在钩子和最强卖点。
- 安全区（经验值，以真机为准）：底部约 20% 是标题和商品卡，右侧约 15% 是点赞按钮，顶部约 8% 是状态栏；脚本默认已避开。
- 只要字幕文件：渲染后 `build/` 下有 `timing.json`，可以 `python3 scripts/make_subs.py build/timing.json -o build/subs.ass --srt build/subs.srt` 单独生成。

## 多语言版本

一份 `storyboard.json`，每镜加 `line_en` / `sub_en`（有花字就加 `title_en` / `cta_en`），顶层加 `tag_en`，用 `--lang en` 渲染。缺的字段回退到中文原字段。

```bash
python3 scripts/assemble.py storyboard.json --lang en --voice en-US-AndrewNeural --rate "+5%" -o out/video-en.mp4 --build build/en
python3 scripts/assemble.py storyboard.json --lang id --voice id-ID-GadisNeural -o out/video-id.mp4 --build build/id
python3 scripts/assemble.py storyboard.json --lang th --voice th-TH-PremwadeeNeural --font "Noto Sans Thai" -o out/video-th.mp4 --build build/th
```

- **本地化改写，不直译**：保留卖点，换成当地说法和场景；英文约 2.5 词/秒，每句词数 ≈ 镜头秒数 × 2.5。
- 单位按当地习惯（oz、°F），数值必须和原文等价；不新增卖点和承诺。
- 每种语言用独立 `--build` 目录；至少让母语者看一遍钩子、CTA 和品牌读音。
- 市场与音色对照见 [references/voices-and-fields.md](references/voices-and-fields.md)。

## 和极光 AI 配合

本 skill 自己不扣积分。素材相关的命令（本目录 `scripts/jiguang.py`）：

| 做什么 | 命令 |
| --- | --- |
| 下载已完成的任务 | `python3 scripts/jiguang.py status gen_… --download assets/gen` |
| 最近的任务 | `python3 scripts/jiguang.py list` |
| 缺镜头素材 | 交给 `jiguang-image-to-video`（单镜）或 `jiguang-selling-point-storyboard`（批量），会先报价 |
| 成片放进画布 | 只能放极光任务（`canvas --generation gen_…`）；本地合成的成片直接交付文件 |

## 检查清单

- [ ] 素材都在；视频镜头时长不超过片段长度
- [ ] 成片时长、分辨率正确（`ffprobe out/video.mp4`）
- [ ] 抽 3 帧：字幕不压商品、不进底部 UI 区
- [ ] 听一遍：配音清楚、BGM 不抢、开头无爆音、数字读音正确
- [ ] BGM 有授权（`auto` 合成音乐可放心用）；素材、字体有授权
- [ ] 平台对 AI 配音 / AI 生成内容的标注要求已按官方最新规则处理

## 常见问题

| 问题 | 修复 |
| --- | --- |
| `ffmpeg failed` | 看脚本打印的报错末尾；常见是路径错或 ffmpeg 缺 libass / libx264 |
| `No such filter: 'ass'` | ffmpeg 没编译 libass，换完整版 ffmpeg |
| 中文显示成方框 | 装 CJK 字体，或 `--font` 指定已安装字体 |
| `edge-tts failed` / 超时 | 网络问题，脚本会重试；换网络或先 `--tts none` 预览 |
| 视频镜头提前结束、声画错位 | 片段太短：缩短 `line`，或设 `duration`，或生成更长片段 |
| 生成片段的原声没了 | 脚本统一去掉片段声音；要保留就不经过本脚本合成那段 |
| 画面边缘糊 | 素材分辨率低；换 ≥1080px 图片，或把 `motion` 改成 `static` |
| 商品被裁掉 | 该镜设 `"fit": "blur"` |
| 想要 1:1 / 16:9 | `--size 1080x1080` / `--size 1920x1080`，字号自动按比例 |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/demo-zh.webp" width="220"> <img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/demo-en.webp" width="220">

同一份 [storyboard](https://github.com/tk-jiguang/jiguang-ai-skills/blob/main/examples/demo-blender/4-storyboard.json) 渲染出中文、英文两版。

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）：`ffmpeg-auto-assemble`、`ai-voiceover-edge-tts`、`subtitles-and-text-effects`、`multilingual-dubbing` 四个 skill 的流程与规则；脚本 `assemble.py`、`tts_edge.py`、`make_subs.py`、`make_bgm.py`、`make_cards.py`、`preview.py` 原样收录
- [rany2/edge-tts](https://github.com/rany2/edge-tts)（LGPL-3.0）：作为依赖安装，本仓库不包含其代码
