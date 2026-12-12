# 换品改写输出示例

> 照着上面的拆解，用 `jiguang-viral-remake` 把结构套到一件开衫（虚构商品）上：`--language en --seconds 10 --strength balanced`，改写不扣积分。再用 `render-plan` 交给视频模型出片，得到 [remake-cardigan.mp4](https://cdn.jsdelivr.net/gh/tk-jiguang/jiguang-ai-skills@main/docs/media/remake-cardigan.mp4)（2026-11 实测，按现在 1 积分 = ¥1 换算是 1 积分）。

卖点（只用这些，不编别的）：Oversized relaxed fit / Chunky cable-knit texture / Wooden buttons and two patch pockets

| 镜头 | 秒数 | 作用 | 画面 | 口播 |
| --- | --- | --- | --- | --- |
| 1 | 2 | 钩子 | 明亮室内，背景有绿植，出镜的人微笑看向镜头，双手捧着这件 Cable-knit cardigan；中近景，固定机位，平视角度。 | Want a cozy layer but hate tight clothes? |
| 2 | 2 | 使用演示 | 第一人称俯拍特写，双手扣上 Cable-knit cardigan 的木制纽扣，然后将手插进两侧的贴袋；固定机位，快切两个动作。 | Features wooden buttons and two patch pockets. |
| 3 | 2 | 卖点 | Cable-knit cardigan 平铺在木板上，背景有柔和光影，特写展示衣服表面的针织纹理；固定机位，无运镜。 | Love this chunky cable-knit texture. |
| 4 | 2 | 证据 | 户外草地场景，出镜的人穿着 Cable-knit cardigan 站在木桌旁，旁边有编织篮，微笑展示衣服的宽松效果；中景，固定机位，自然光。 | The oversized relaxed fit is just perfect. |
| 5 | 2 | 行动号召 | Cable-knit cardigan 居中平铺在木板上，背景有柔和光影；固定机位，无运镜。 | Tap the link below to grab yours. |

出片建议参数：`{"duration": 10, "aspect_ratio": "9:16"}`

> ⚠ 复核这份改写时要注意：镜头 3、4 的口播「Love this…」「…is just perfect」是主观评价，出镜的又是 AI 人物，按本仓库的规矩应改成描述句（如「Chunky cable-knit texture.」「Relaxed oversized fit.」），可以带 `--current-file` 和 `--instruction "口播改成描述句，不用第一人称评价"` 让改写再出一版。演示视频里这段模型自带的声音已替换为背景音乐，并加了「AI-generated demo」标注。
