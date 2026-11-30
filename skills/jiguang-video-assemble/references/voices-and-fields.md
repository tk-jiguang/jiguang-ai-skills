# 音色、字段与时间轴参考

## 一、中文音色（edge-tts）

| 场景 | 推荐音色 |
| --- | --- |
| 活力种草（男） | `zh-CN-YunxiNeural` |
| 亲切种草（女） | `zh-CN-XiaoxiaoNeural` / `zh-CN-XiaoyiNeural` |
| 激情促销 | `zh-CN-YunjianNeural` |
| 专业讲解 | `zh-CN-YunyangNeural` |
| 台湾 / 香港 | `zh-TW-HsiaoChenNeural` / `zh-HK-HiuMaanNeural` |

全部音色：`python3 scripts/tts_edge.py --list zh-CN`。音色列表由微软在线服务提供，可能变化，以 `--list` 为准。

## 二、出海市场音色

| 市场 | 音色示例（`--voice`） | 字体提示 |
| --- | --- | --- |
| 美国 | `en-US-AndrewNeural`（男）· `en-US-AvaNeural`（女）· `en-US-EmmaNeural` | |
| 英国 | `en-GB-SoniaNeural` | |
| 印尼 | `id-ID-GadisNeural` | |
| 泰国 | `th-TH-PremwadeeNeural` | 需泰文字体，如 `--font "Noto Sans Thai"` |
| 越南 | `vi-VN-HoaiMyNeural` | |
| 马来西亚 | `ms-MY-YasminNeural` | |
| 菲律宾 | `fil-PH-BlessicaNeural` | |
| 日本 / 韩国 | `ja-JP-NanamiNeural` / `ko-KR-SunHiNeural` | CJK 字体通常可用 |
| 墨西哥 / 巴西 | `es-MX-DaliaNeural` / `pt-BR-FranciscaNeural` | |

查看：`python3 scripts/tts_edge.py --list en-` / `--list id-ID`。

## 三、多语言字段示例

```json
{"image": "assets/infographic.png", "fit": "blur",
 "line": "早上装满冰块，到晚上冰块还在。", "sub": "早上装满冰块|到晚上**冰块还在**", "title": "长效保冰",
 "line_en": "Fill it with ice in the morning, it's still there at night.",
 "sub_en": "Ice in the morning|**still there at night**", "title_en": "Ice all day"}
```

（示例卖点仅演示写法，真实使用必须是测过的事实。）

本地化提示词：

```text
把这份中文带货 storyboard 本地化为 {美国英语}，面向 {TikTok Shop US} 用户：
- 不直译，用当地常见说法和场景；保留所有卖点，不新增数据或承诺
- 每句词数 ≤ 原镜头秒数 × 2.5；字幕可用 | 分段、**加粗** 1 个关键词
- 每个 shot 输出 line_en / sub_en（原本有 title/cta 的加 title_en / cta_en），顶层输出 tag_en
- 品牌名保持原拼写；单位换算为当地习惯，数值必须等价
storyboard：{粘贴}
```

## 四、时间轴 JSON（单独生成字幕时用）

渲染后 `build/timing.json` 自动生成；也可以手写：

```json
{"size": [1080, 1920], "cues": [
  {"start": 0.10, "end": 2.70, "text": "冰水撑不到中午？", "style": "Hook"},
  {"start": 0.15, "end": 2.60, "text": "冰水不到中午就**变温**了？", "style": "Sub"},
  {"start": 0.00, "end": 17.0, "text": "AURA 保温杯", "style": "Tag"},
  {"start": 14.2, "end": 17.0, "text": "点击下方小黄车 ›", "style": "CTA"}]}
```

四种样式：**Sub**（底部字幕）· **Hook**（弹出式大花字）· **Tag**（左上角贴纸）· **CTA**（行动号召按钮）。

```bash
python3 scripts/make_subs.py build/timing.json -o build/subs.ass --srt build/subs.srt
ffmpeg -i in.mp4 -vf "ass=build/subs.ass" -c:a copy out.mp4
```

## 五、混音与画面细节

- 图片镜头用逐帧缩放裁切做推拉，比 `zoompan` 抖动小；`punch` 是 0.35 秒快速推近，钩子专用。
- 转场：每镜多渲染半个转场长度，转场居中在镜头分界，配音起点不被转场吃掉。
- 混音：配音按镜头起点放置；BGM 默认 -20 dB，有人声时再压约 10 dB；最后两遍响度标准化到约 -14 LUFS、TP -1.5 dB。
- 字幕：按真实配音时长生成，libass 烧录，同时导出 `.srt`。

## 六、结尾卡主题

`make_cards.py --theme` 可选主题见 `python3 scripts/make_cards.py --help`；`--size` 默认 1080x1920，主图视频用 `--size 1080x1080`。
