# 演示：一张商品照 → 整套图 → 15 秒带货视频

仓库首页的示例图和视频就是用这里的文件真实跑出来的（2026-11，极光 AI）。商品是虚构的无品牌随行榨汁杯和开衫，所有画面均为 AI 生成，卖点数字仅作演示。

| 步骤 | 文件 | 用到的 skill | 2026-11 实测花费（按现在 1 积分 = ¥1 换算） |
| --- | --- | --- | --- |
| 1. 生成两张「手机随手拍」输入图 | `1-inputs.jobs.json` | `jiguang-ai` | 2 张 × 0.03 积分 |
| 2. 白底主图、场景、卖点、细节、尺寸、海报、节日换景、A+ 横幅、模特上身 | `2-listing-set.jobs.json` | 主图套图、白底主图、场景图、详情页、海报、批量改图、模特上身 | 10 张 × 0.03 积分 |
| 3. 三段 6 秒竖屏镜头 | `3-video-clips.jobs.json` | `jiguang-image-to-video`、`jiguang-ugc-video-ad` | 3 条 × 0.8 积分 |
| 4. 本地剪成 15 秒成片（配音、字幕、BGM） | `4-storyboard.json` | `jiguang-video-assemble` | 免费（本地） |
| 5. 拆解成片 → 换成开衫重写镜头 → 出片 | 见 [../viral-remake-demo](../viral-remake-demo) | 爆款拆解、爆款复刻 | 0.19 + 1 积分 |

全部合计约 4 积分。jobs 文件里的模型 id（`gpt-image-2.6`、`gemini-omni-1.2-2`）是当时可用的，模型和价格都会调整，以运行时 `models` 返回和预览报价为准，跑之前按需替换。

## 自己跑一遍

在仓库根目录：

```bash
python3 scripts/jiguang.py batch examples/demo-blender/2-listing-set.jobs.json                     # 预览数量和总价，不扣费
python3 scripts/jiguang.py batch examples/demo-blender/2-listing-set.jobs.json --yes --wait --download out/
python3 scripts/jiguang.py batch examples/demo-blender/3-video-clips.jobs.json --yes --wait --download clips/
python3 scripts/assemble.py examples/demo-blender/4-storyboard.json -o out/demo-zh.mp4                # 需 ffmpeg + pip install pillow numpy edge-tts
python3 scripts/assemble.py examples/demo-blender/4-storyboard.json --lang en --voice en-US-AvaNeural -o out/demo-en.mp4
```

jobs 文件里的参考图指向 `docs/media/` 下的压缩图，相对路径按 jobs 文件所在目录解析。`4-storyboard.json` 里的素材路径相对 storyboard 文件，跑之前把 `out/`、`clips/` 下载结果放到 `examples/demo-blender/` 下面，或改成你自己的路径。
