---
name: jiguang-ai
description: "极光 AI 接入与通用出图出视频：配置 API Key、查模型和实时价格、报价、出图、图生视频、文生视频、批量生成、上传素材、把结果放进极光画布。其他 jiguang-* skill 都依赖它的调用方式。Use when the user says 极光, 极光AI, 91jiguang, 出图, 生图, 改图, 做视频, 生成视频, 图生视频, 文生视频, 查模型, 多少积分, 配置 Key, API Key, generate image, generate video, Seedance, Veo, Wan, GPT-Image, Nano Banana, Seedream — or when another jiguang skill needs to call the API."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 极光 AI 出图出视频 · Jiguang AI

用一个 API Key 调用极光 AI 上的图片和视频模型（GPT-Image、Nano Banana、Seedream、Seedance、Veo、Wan、Grok、MiniMax 等），按积分计费，失败自动退回。本仓库其他 skill（主图、套图、详情页、爆款复刻、主图视频……）都通过这里的方式调用。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-ai/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用极光给这张保温杯图出一张 1:1 白底主图
查一下极光现在哪些视频模型能做 10 秒竖屏，各多少积分
把 ./photos 里的 6 张商品图各做一条 5 秒主图视频，先报总价
```

## 第一次使用：配置 Key

1. 先检查：`python3 scripts/jiguang.py check`。能列出模型数量就说明已配置好，跳过本节。
2. 没有 Key：请用户打开 <https://vi.91jiguang.com/developer> 登录后创建 API Key（形如 `jg_live_...`）。
3. 保存 Key（二选一）：
   - 用户自己在终端运行 `python3 scripts/jiguang.py set-key`，粘贴 Key（输入不显示），保存在 `~/.config/jiguang/api_key`（权限 600）；
   - 或设置环境变量 `JIGUANG_API_KEY`（也兼容 `AI_MEDIA_API_KEY`）。
   - 用户把 Key 直接发给你时，用管道写入：`printf '%s\n' '<Key>' | python3 scripts/jiguang.py set-key`，之后不要在回复、文件或日志里重复 Key。
4. 不要向用户要账号密码；不要把 Key 写进项目代码、提交记录或截图。

已经配置了名为 `ai-media` 的 MCP 服务（地址 `https://vi.91jiguang.com/api/mcp`）时，也可以直接用 MCP 工具，对应关系见下文。

## 通用流程

1. **查模型（不扣费）**

   ```bash
   python3 scripts/jiguang.py models --type image        # 图片模型、价格、参数、参考图上限
   python3 scripts/jiguang.py models --type video        # 视频模型
   python3 scripts/jiguang.py model seedance-2.0-fast    # 某个模型的完整参数和组合限制
   ```

   模型、参数、价格经常调整，**每次以返回为准，不凭记忆写死**。挑模型看三点：支不支持参考图（`参考图≤N`）、参数里有没有要的比例/时长/分辨率、价格。另外两条：做静态商品图不要选标了【动图】的模型；商用成片避开名称带「有水印」的模型，或先告诉用户会有水印。视频模型有 `mode` 参数时，带参考图要选 `first-frame` 或 `reference`，默认的 `text-to-video` 不收图。

2. **报价（不扣费）**

   ```bash
   python3 scripts/jiguang.py quote --model <id> --param aspect_ratio=9:16 --param duration=10
   ```

   参数组合不被支持时会直接提示，换一组再报。

3. **跟用户确认**：说清用哪个模型、几张/几条、预计多少积分。用户已经明确要的单张图可以直接出；批量、视频一定先确认。

4. **提交并等结果**

   ```bash
   # 出图：参考图可以是网络链接、asset_*，或本地文件（自动上传，≤20MB）
   python3 scripts/jiguang.py generate --model <图片模型> \
     --prompt-file prompt.txt --image ./product.jpg \
     --param aspect_ratio=1:1 --yes --wait --download out/

   # 图生视频：把商品图或刚出的图放进 --image
   python3 scripts/jiguang.py generate --model <视频模型> \
     --prompt-file shot.txt --image out/main.png \
     --param duration=5 --param aspect_ratio=9:16 --yes --wait --download out/
   ```

   - 不加 `--yes` 只预览报价，不会扣费。
   - 同一条命令重跑不会重复扣费（按请求内容生成幂等键）；同一提示词想再出一版，加 `--variant 2`。
   - `--wait` 等到结束；视频可能要几分钟，超时会提示用 `status <gen_id> --wait` 接着等。
   - 结果链接会过期，交付时用 `--download` 存下来。

5. **批量**：写 `jobs.json`（数组，每项 `{"name", "model", "prompt", "images": [], "params": {}}`），先预览总价：

   ```bash
   python3 scripts/jiguang.py batch jobs.json                     # 预览数量和总价
   python3 scripts/jiguang.py batch jobs.json --yes --wait --download out/
   ```

   `images` 里的本地路径按 jobs.json 所在目录找；本地文件在加 `--yes` 时才上传。下载目录里会生成 `manifest.json`（任务名 → 本地文件），方便回填分镜或拼图。

6. **放进画布继续改（可选）**：`python3 scripts/jiguang.py canvas --title "保温杯主图" --generation gen_xxx`，把返回的链接发给用户，登录同一个极光账号即可在网页里接着编辑。

## 其他命令

| 命令 | 用途 |
| --- | --- |
| `status <gen_id> [--wait] [--download 目录]` | 查任务、接着等、下载 |
| `list [--status succeeded]` | 最近的任务 |
| `upload <文件...>` | 上传本地图片/MP4，得到 `asset_*` |
| `breakdown 原片.mp4 --yes --wait --out out/brk` | 爆款拆解（0.38 积分），详见 `jiguang-viral-breakdown` |
| `clone-plan --breakdown brk_… --product-name …` | 照着爆款给自己的商品写镜头表，详见 `jiguang-viral-remake` |
| `render-plan out/plan.json --model <视频模型>` | 用改写结果出片 |

所有命令加 `--json` 输出 JSON，方便程序读。

## MCP 对应关系

| 命令行 | MCP 工具 |
| --- | --- |
| `models` | `list_image_models` / `list_video_models` |
| `generate` | `create_image_generation` / `create_video_generation`（传 `confirmed: true` 和 `idempotency_key`，见下） |
| `status` | `get_generation` |
| `upload` | `prepare_image_upload` / `prepare_video_upload` |
| `breakdown` / `breakdown-get` | `create_viral_breakdown` / `get_viral_breakdown` |
| `clone-plan` / `clone-plan-get` | `create_clone_plan` / `get_clone_plan` |
| `canvas` | `create_canvas` + `import_generation_to_canvas` |

MCP 的 `idempotency_key` 怎么给：按任务内容起一个固定的名字（例如 `cup-main-01`、`cup-scene-02`）。超时、报错后重试**同一个任务**时原样复用这个键，不会重复扣费；只有用户要再出一版不同结果时才换新键（例如 `cup-main-01-v2`）。

## 写提示词的通用要点

- 有商品图时一定作为参考图传入，并在提示词里写「保持商品形状、颜色、Logo、材质与参考图一致」。
- 先写主体，再写场景、光线、构图、画幅；电商图避免让模型生成大段文字，文字后期加更稳。
- 不写他人品牌、明星、绝对化用语（最、第一、100%），不编造销量和认证。
- 提示词按 UTF-8 字节限制长度（模型目录里 `max_bytes`），长提示词放文件用 `--prompt-file`。

## 检查清单

- [ ] `check` 通过；没有把 Key 写进任何文件
- [ ] 模型和参数来自本次 `models` / `model` 返回
- [ ] 扣费前已告诉用户模型、数量、预计积分，并得到同意
- [ ] 结果已下载或提醒用户保存
- [ ] 失败任务已说明原因，没有重复提交「补单」

## 常见问题

| 现象 | 处理 |
| --- | --- |
| `missing_api_key` / `invalid_api_key` | 到开发者中心复制最新 Key，重新 `set-key` |
| `insufficient_credits` | 积分不足，请用户到 <https://vi.91jiguang.com> 充值 |
| `invalid_parameters` / `model_changed` | 重新 `model <id>`，按最新参数改 |
| 参数组合不被支持 | 换时长/比例/分辨率组合，`model <id>` 里看 `allowed_combinations` |
| `prompt_too_long` | 精简提示词 |
| 429 / 503 繁忙 | 命令会按 Retry-After 用同一个幂等键自动重试；仍失败就稍后再跑同一条命令 |
| 任务 `failed` | 看失败原因；内容审核类换个描述，积分已自动退回 |
| 等待超时 | 任务还在跑，用 `status <gen_id> --wait` 接着等，不要重新提交 |

更多说明：<https://vi.91jiguang.com/api/v1/agent-guide.md> · 实时价格：<https://vi.91jiguang.com/model-pricing>

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/showcase-listing-set.webp" width="640">

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

命令行的组织方式参考了 [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）「每个 skill 自带脚本」的做法。
