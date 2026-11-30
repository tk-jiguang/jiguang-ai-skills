---
name: jiguang-platform-export
description: "平台导出与封面：把一条带货母版视频一键转成 TikTok Shop、抖音、视频号、小红书、淘宝主图视频、亚马逊等平台推荐的画幅和编码（9:16、3:4、1:1、16:9，模糊填充或裁切），叠加 UI 安全区检查；再出 3–4 套封面加 6–10 个标题做 A/B，封面底图可用极光 AI 生成干净无字的版本。Use when the user asks for 导出, 导出规格, 尺寸, 分辨率, 画幅, 上传要求, 安全区, 封面, 首图, 标题, 封面 A/B, export for TikTok Shop / Douyin / Xiaohongshu / Amazon, thumbnail, cover image, title variants, click-through rate."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 平台导出与封面 · Platform Export & Covers

一条母版（建议 1080×1920、30fps）→ 各平台文件 + 规格报告；再出几套封面和标题，按「一次只改一个变量」做 A/B。导出和封面在本机跑，不扣积分；只有用极光 AI 生成封面底图时才扣积分。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供 · 导出与封面脚本来自 xianyu110/ecommerce-video-skills（MIT）
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-platform-export/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-platform-export 把 out/video.mp4 导出 TikTok Shop、小红书和亚马逊版本
给这条视频做 3 个封面 A/B，标题帮我写
用极光给我出一张没有字的 3:4 封面底图，再把标题加上去
```

## 环境

`pip install pillow numpy`，ffmpeg。

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 母版视频 | 是 | 建议 9:16、1080×1920，字幕已在安全区内 |
| 目标平台 | 是 | 见下表预设 |
| 封面底图 | 封面时建议 | 没有字幕的干净图：`build/stillXX.png`（`jiguang-video-assemble` 渲染时生成）、商品场景图，或用极光 AI 生成 |
| 钩子 / 卖点 | 写标题时 | 可来自 `jiguang-hook-3s-script` |

## 导出预设

| `--platform` | 输出 | 用途 / 上传前要去后台确认的 |
| --- | --- | --- |
| `tiktok-shop` | 1080×1920 · 30fps | TikTok Shop 商品 / 联盟视频；以 Seller Center 为准 |
| `tiktok` | 1080×1920 · 30fps | TikTok 信息流 |
| `douyin` | 1080×1920 · 30fps | 抖音信息流 / 商品视频；以创作者中心为准 |
| `channels` | 1080×1920 · 30fps | 视频号；信息流预览可能裁切，主体和标题放中部 |
| `xiaohongshu` | 1080×1440（3:4） | 小红书信息流 |
| `taobao-main` / `taobao-3x4` | 1080×1080 / 1080×1440 | 淘宝 / 天猫主图视频；以千牛后台为准 |
| `amazon` | 1920×1080（16:9） | 亚马逊商品视频；以 Seller Central 为准 |
| `square` | 1080×1080 | Shopee / Lazada / 通用信息流 |

编码统一：H.264 High、yuv420p、CRF 20 + 码率上限、AAC 160k 48 kHz、`+faststart`。这些是**稳妥的推荐编码，不是官方上限**；时长、文件大小、能否放价格 / 外链等，上传前在各平台后台确认。

## 步骤：导出

```bash
python3 scripts/export_platform.py out/video.mp4 --platform tiktok-shop xiaohongshu amazon --outdir out/export
python3 scripts/export_platform.py out/video.mp4 --platform all --outdir out/export
python3 scripts/export_platform.py out/video.mp4 --platform xiaohongshu --mode crop --focus-y 0.4   # 裁切而不是模糊填充
python3 scripts/export_platform.py out/video.mp4 --safe-preview out/safe.png                        # 叠加安全区检查图
```

1. 选转换方式：`blur`（默认，保留完整画面，空白处模糊填充）或 `crop`（填满画面，会裁边 → 检查字幕和商品）。
2. 读 `out/export/export_report.json`：每个文件的分辨率、时长、大小和注意事项。
3. 9:16 转 16:9 时字幕会变小：重要平台建议用 `jiguang-video-assemble` 加 `--size 1920x1080` **重新渲染**，而不是转码。
4. 安全区（经验值，以真机为准）：顶部状态栏约 9%、右侧按钮栏约 15% 宽、底部文案 / 商品卡约 22%。

## 步骤：封面与标题 A/B

1. **写标题**：每个 ≤14 字，覆盖不同类型（下表）；另写 4 条发布文案（≤60 字，带 2–3 个话题标签）。
2. **准备底图**：优先用没有字幕的干净图；没有就用极光 AI 生成（见下文）。
3. **生成封面**：

   ```bash
   python3 scripts/cover_ab.py out/video.mp4 --images build/still00.png assets/gen/cover-1.png \
       --titles "冰水撑不到中午？|早上的冰，晚上还在|通勤包里不漏水" --ratio 3:4 --outdir out/covers
   python3 scripts/cover_ab.py out/video.mp4 --titles "A 标题|B 标题" --ratio 9:16   # 不给底图就从成片自动挑清晰帧（可能带字幕）
   ```

   输出 `cover_A.jpg`、`cover_B.jpg` … 和对比图 `ab_sheet.jpg`，版式自动轮换（黄字黑描边 / 白字红描边 / 黄底黑字横幅 / 半透明黑底白字）。
4. **设计测试**：一次只改一个变量（标题或底图或版式）；同时段、相近流量发布；平台有自带的封面 / 标题测试就用平台的。
5. **记录**数据（下表），以点击率、完播率为准，不凭感觉选。

### 标题公式

| 类型 | 示例（虚构保温杯） |
| --- | --- |
| 痛点提问 | 冰水撑不到中午？ |
| 结果 | 早上的冰，晚上还在 |
| 场景 | 通勤包里不漏水的杯子 |
| 数字清单 | 选保温杯看这 3 点 |
| 反差 | 看着普通，其实很能扛 |
| 对比 | 普通杯 vs 这只，放 8 小时（需真实测过） |

### A/B 记录表

| 版本 | 标题 | 底图 | 版式 | 发布时间 | 曝光 | 点击率 | 完播率 | 结论 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | | | | | | | | |
| B | | | | | | | | |

## 用极光 AI 生成封面底图（可选，扣积分）

1. 查图片模型（不扣费）：`python3 scripts/jiguang.py models --type image`，选支持参考图、比例有 3:4 / 9:16 的（例如 `gpt-image-2.6`、`nano-banana-2.1`、`seedream-5.5`，以返回为准）。
2. 提示词要点：商品与参考图完全一致、主体清晰居中偏下、**上方留出 1/3 干净空白放标题**、背景简洁、**画面中不出现任何文字**（标题由 `cover_ab.py` 加，模型写的字容易乱码）。
3. 预览 → 确认 → 生成：

   ```bash
   python3 scripts/jiguang.py generate --model <图片模型 id> --prompt-file cover.txt --image ./product/white.jpg --param aspect_ratio=3:4
   python3 scripts/jiguang.py generate --model <图片模型 id> --prompt-file cover.txt --image ./product/white.jpg --param aspect_ratio=3:4 \
     --yes --wait --download assets/gen --name cover-1
   ```

   要 2–3 张不同底图做 A/B，写 `jobs.json` 用 `batch`，先预览总价。

## 调用极光 AI

| 做什么 | 命令行（本目录 `scripts/jiguang.py`） | MCP 工具（已配置 `ai-media` 时） |
| --- | --- | --- |
| 检查 Key | `python3 scripts/jiguang.py check` | `list_image_models` |
| 查图片模型 | `python3 scripts/jiguang.py models --type image` | `list_image_models` |
| 出底图 | `python3 scripts/jiguang.py generate --model <id> --prompt-file cover.txt --image 商品图 --param aspect_ratio=3:4 [--yes --wait --download assets/gen]` | `create_image_generation`（`confirmed: true` + 固定 `idempotency_key`）→ `get_generation` |
| 批量底图 | `python3 scripts/jiguang.py batch jobs.json [--yes --wait --download assets/gen]` | 逐个创建 |

- 不带 `--yes` 只预览报价；用户同意再提交。
- 没有 Key：请用户到 <https://vi.91jiguang.com/developer> 创建，再运行 `python3 scripts/jiguang.py set-key`。

## 检查清单

- [ ] 每个导出文件本地能播、音画同步
- [ ] `crop` 模式下字幕和商品没被裁
- [ ] 已在平台后台确认时长和大小限制
- [ ] 标题 ≤14 字，手机缩略图看得清；3:4 裁切后标题完整
- [ ] 封面商品可识别，文字不压商品；底图里没有模型写的乱码字
- [ ] 一次只改一个变量；数据记录完整
- [ ] 无绝对化用语、无虚假数据

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 上传后变糊 | 平台二次压缩；保证源 1080p、码率别太低，少用大面积细噪点和渐变 |
| 文件太大传不上 | 缩短时长，或再压一遍：`ffmpeg -i in.mp4 -c:v libx264 -b:v 6M -maxrate 6M -bufsize 12M -c:a copy out.mp4` |
| 横版字幕太小 | 用 `jiguang-video-assemble --size 1920x1080` 重新渲染 |
| 有黑边 | 用默认 `blur` 或 `crop` 模式 |
| 封面叠了两层字 | 用 `--images` 传干净底图，不要用成片帧 |
| 自动选帧糊 | `--frame-time 秒数` 指定帧，或传 `--images` |
| 测试结论不稳定 | 样本太小：拉长测试周期，只比较差距明显的版本 |

## 致谢

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）：`platform-spec-export` 的平台预设、安全区与编码规则，`cover-title-ab` 的标题公式、版式与 A/B 方法；脚本 `export_platform.py`、`cover_ab.py` 原样收录
