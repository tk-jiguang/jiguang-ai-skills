---
name: jiguang-viral-remake
description: "爆款复刻出片：照着一条已拆解的爆款带货视频，用极光 AI 给自己的商品写镜头表（结构复刻，或保留原片动作运镜只换商品和人的替换元素模式），用户确认后挑合适的视频模型报价出片。Use when the user says 爆款复刻, 照着这条拍, 仿拍, 复刻爆款, 换成我的产品, 同款结构出一条, 对标视频出片, 替换元素, 换品复刻, remake this viral video, clone this TikTok with my product, replicate a viral ad, copy the structure."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 爆款复刻出片 · Viral Remake

拆解 → 换成你的商品写镜头表 → 你确认 → 挑模型报价 → 出片。全程走极光 AI，镜头表改写不扣积分，只有出片扣积分。

复刻的是**结构、节奏、证明方式**，台词和画面全部按你的商品重写，不照搬原片。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-viral-remake/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-viral-remake 照着 ./对标/爆款.mp4 给我的保温杯出一条 10 秒英文视频，商品图在 ./product/
brk_123 这条拆解，换成我的筋膜枪复刻，卖点：静音、6 档力度、续航 2 周
原片的动作和运镜都不要改，只把商品换成我的、人换成这个模特（替换元素）
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 拆解 | 是 | 已成功的 `brk_` 编号；没有就先用 `jiguang-viral-breakdown` 拆（0.38 积分） |
| 商品名 | 是 | ≤40 字 |
| 卖点 | 强烈建议 | 一行一个，≤800 字。**只会用这些**；不给就只写展示动作，不编功能和参数 |
| 商品图 | 建议 | 最多 6 张，网络链接或本地图片（自动上传）。白底图 + 细节图效果最好 |
| 口播语言 | 否 | en / es / pt / id / ms / vi / th / ja / zh，默认 en |
| 成片秒数 | 否 | 4–30，**按要用的视频模型支持的时长填**，默认取原片时长 |
| 人物图 | 替换元素时 | 原片有人露脸时必须给（最多 3 张）；原片只拍手或商品就加 `--no-face` |

## 选模式

| 模式 | 怎么做 | 适合 | 命令 |
| --- | --- | --- | --- |
| **A 保守同构** | 节拍、钩子类型、证明方式都贴着原片，只换商品和卖点 | 同类目、想要最接近原片手感（类似「忠实复刻」） | `--strength conservative` |
| **B 同构换钩子** | 节拍和证明不变，开头换一种钩子 | 同类目已有很多人仿过这个开头 | `--strength balanced --instruction "开头换成【对比】钩子：…"` |
| **C 同构换证明** | 节拍和钩子不变，证明从口播数字改成演示 / 对比，或反过来 | 卖点数字测不全、但能拍演示 | `--strength balanced --instruction "证明方式改成手部演示，不报数字"` |
| **D 跨类目换品** | 只保留节拍和情绪弧线，场景、动作按新类目重写 | 原片卖 A 类，你卖 B 类（例如美妆结构套到厨具） | `--strength bold --instruction "场景换成厨房，演示切菜"` |
| **替换元素** | 原片当参考视频，保留动作和运镜，只换商品和出镜的人；不调 AI、立即返回 | **只限用户自己拥有或已获授权的视频**，原片动作很好、只想换货换人 | `--mode replace` |

拿不准时默认 A，生成后再按用户意见改。

## 步骤

1. **准备拆解**：用户只给了视频 → 先按 `jiguang-viral-breakdown` 拆，记下 `brk_`。拆解建议用接口上传的原片，替换元素模式才能自动拿到参考视频。
2. **先看视频模型**（不扣费）：`python3 scripts/jiguang.py models --type video`。按下面「挑模型」初选 1–2 个，确定成片秒数和比例（复刻默认 9:16）。
3. **收集卖点**：只用用户确认过的事实。原片里的「10 万好评」「第一」之类一律不带过来。
4. **写镜头表**（不扣积分，占每日改写次数）：

   ```bash
   python3 scripts/jiguang.py clone-plan --breakdown brk_123 --product-name "保温杯" \
     --selling-points-file selling.txt --language en --seconds 10 \
     --product-image ./product/white.jpg --product-image ./product/detail.jpg \
     --strength conservative --wait --out out/plan/v1
   ```

   改写不扣积分，但占每日改写次数；本地商品图 / 人物图会上传到用户的极光账号（占存储），提交前跟用户说一声。结果存到 `out/plan/v1.json`。把 `result.shots` 逐镜讲给用户：秒数、画面、口播。
5. **按用户意见改**：
   - 整表改：`--current-file out/plan/v1.json --instruction "第二镜改成户外场景，口播更口语" --out out/plan/v2`
   - 只改一个镜头：再加 `--shot-index 2`（会自动带上 v1.json 里的 `result.setting`）
   - 改写会重算 `result.generation.input`（出片提示词），始终用最新一版出片。
6. **报价出片**（扣积分）：

   ```bash
   python3 scripts/jiguang.py render-plan out/plan/v2.json --model <视频模型 id>          # 预览：参数 + 预计积分
   python3 scripts/jiguang.py render-plan out/plan/v2.json --model <视频模型 id> --yes --wait --download out/video
   ```

   把模型、时长、预计积分告诉用户，同意后才加 `--yes`。命令会自动带上改写建议的 `duration`、`aspect_ratio`；模型不支持会直接报错，换模型或用 `--param` 调整。
7. **交付**：给出本地文件路径和链接（链接会过期）。需要配音字幕、导出各平台、做封面 → `jiguang-video-assemble`、`jiguang-platform-export`。想在网页继续改 → `python3 scripts/jiguang.py canvas --title "保温杯复刻" --generation gen_…`。

## 替换元素模式

> ⚠ 替换元素会保留原片的动作和运镜，等于把原片当素材用。**只在用户自己拥有、或已获得授权的视频上用**（例如自家店铺以前的视频、签约达人授权的视频）；别人的爆款只能用上面的结构复刻（A–D）。开始前先问用户这条视频的来源和授权，没有授权就改用结构复刻。人物图也要有本人授权。

```bash
python3 scripts/jiguang.py clone-plan --breakdown brk_123 --mode replace --product-name "保温杯" \
  --product-image ./product/white.jpg --person-image ./model/front.jpg --wait --out out/plan/replace
```

- 原片有人露脸 → 必须给人物图；只拍手或商品 → 加 `--no-face`，不用人物图。
- 拆解时原片是接口上传的，会自动当参考视频；想只用其中一段，先剪好再传 `--source-video ./cut.mp4`（自动读时长，也可 `--source-video-seconds 8`）。
- **出片模型必须能接参考视频**：`models` 输出里有「参考视频≤N」的才行。还要看 `model <id>` 的 `input.videos` 限制，常见几种：
  - `max_duration_seconds` / `max_total_duration_seconds`：参考视频单条 / 合计最长几秒，超了先剪短；
  - `output_within_reference_duration`：成片不能比参考视频长；
  - `max_output_seconds_with_videos`：带参考视频时成片最长几秒；
  - `max_total_with_output_seconds`：参考视频 + 成片合计上限。
- 部分模型对参考视频按秒加收，`render-plan` 的预览报价已经算进去。

## 挑模型

模型和价格会变，每次以 `models` / `model <id>` 返回为准。挑的顺序：

1. **时长**：`duration` 选项里要有你要的秒数，且满足 `allowed_combinations`（例如某些模型 3:4 不支持最短时长）。
2. **比例**：复刻默认 9:16。
3. **参考图数量**：`参考图≤N` 要不少于商品图 + 人物图的张数。
4. **参考视频**：替换元素模式必须支持，并满足上面的时长限制。
5. **价格**：用 `quote` 比较同参数下几个候选的积分，告诉用户差价让用户选。
6. **生成模式**：有 `mode` 参数的模型（参考图生成 / 首帧 / 文生），复刻用 `reference`（参考图生成）。

```bash
python3 scripts/jiguang.py quote --model <id> --param duration=10 --param aspect_ratio=9:16
```

## 调用极光 AI

| 做什么 | 命令行（本目录 `scripts/jiguang.py`） | MCP 工具（已配置 `ai-media` 时） |
| --- | --- | --- |
| 检查 Key | `python3 scripts/jiguang.py check` | `list_video_models` |
| 查视频模型 | `python3 scripts/jiguang.py models --type video` | `list_video_models` |
| 写镜头表 | `python3 scripts/jiguang.py clone-plan --breakdown brk_… --product-name … --wait --out out/plan/v1` | `create_clone_plan` → `get_clone_plan` |
| 查改写结果 | `python3 scripts/jiguang.py clone-plan-get cpl_… --wait --out out/plan/v1` | `get_clone_plan` |
| 预览 / 出片 | `python3 scripts/jiguang.py render-plan out/plan/v1.json --model <id> [--yes --wait --download out/video]` | 把 `result.generation.input` 作为 `create_video_generation` 的 `input`（`confirmed: true` + 固定 `idempotency_key`） |
| 查任务 | `python3 scripts/jiguang.py status gen_… --wait --download out/video` | `get_generation` |
| 放进画布 | `python3 scripts/jiguang.py canvas --title … --generation gen_…` | `create_canvas` + `import_generation_to_canvas` |

- 没有 Key：请用户到 <https://vi.91jiguang.com/developer> 创建，再运行 `python3 scripts/jiguang.py set-key`。不要索要账号密码。
- 同样的命令重跑不会重复扣费；想用同一份镜头表再出一版，加 `--variant 2`。
- 失败的任务积分自动退回，不要为了「补」重复提交；超时用 `status` 查原来的 `gen_`。

## 合规

- 卖点只写用户给的；不编造销量、评分、认证、测试数据；不用「最、第一、顶级、100%」等绝对化用语。
- 不出现他人品牌、Logo、明星；对比用「普通款」，不点名竞品。
- 复刻结构不复制原片的画面、配乐、口播原文、花字原句。
- 人物图要有使用授权；平台对 AI 生成内容的标注要求以官方最新规则为准。

## 检查清单

- [ ] 有成功的 `brk_`；卖点来自用户
- [ ] 成片秒数在所选模型的时长选项里；比例、参考图数量都满足
- [ ] 镜头表已经给用户看过并确认（或按意见改过）
- [ ] 出片前说了模型和预计积分，用户同意后才 `--yes`
- [ ] 替换元素：人物图 / `--no-face` 已处理；模型支持参考视频且时长合规
- [ ] 结果已下载到本地

## 常见问题

| 问题 | 修复 |
| --- | --- |
| `breakdown_not_ready` | 拆解还没完成：`breakdown-get brk_… --wait` 等到 succeeded |
| `assistant_quota_exceeded` / `clone_plan_daily_limit` | 今天的改写次数用完了，明天再来；已有的镜头表可以直接出片 |
| `render-plan` 说参数不支持 | 换支持该时长 / 比例的模型，或 `--param duration=…` 调到模型有的档位（镜头表秒数会对不上，最好用 `--seconds` 重写一版） |
| 商品图太多模型收不下 | 换参考图上限更高的模型，或重写时少传几张 |
| 成片里商品变形 | 商品图换成清晰白底图；镜头表里减少商品本身的大动作（改成手拿、镜头动） |
| 参考视频太长被拒 | 先剪：`ffmpeg -i 原片.mp4 -t 8 -c copy cut.mp4`，再 `--source-video ./cut.mp4` |
| 用户觉得太像原片 | 用 B / C / D 模式重写，换钩子、换证明、换场景 |
| 想加配音字幕 | 出片后交给 `jiguang-video-assemble` |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/remake-cardigan.webp" width="220">

拆解 → 换成开衫重写镜头表（[clone-plan.md](https://github.com/tk-jiguang/jiguang-ai-skills/blob/main/examples/viral-remake-demo/clone-plan.md)）→ 出片。

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）：`viral-remake` 的三个复刻角度（保守同构 / 换钩子 / 换证明）与映射规则
- [wangcanyu/daihuo-fanpai](https://github.com/wangcanyu/daihuo-fanpai)（MIT）：忠实复刻 / 跨类目迁移的模式划分，以及「结构不动只换产品和卖点」「品牌词剥离」等经验
