---
name: jiguang-hook-3s-script
description: "3 秒钩子脚本：给带货短视频写前 3 秒开场，一次出 6–10 版不同钩子类型（台词 + 第一帧画面 + 花字），内置 100 条带货钩子公式和广告法自检，可选用极光 AI 给 Top 3 钩子出首帧图。Use when the user asks for a hook, 开头, 开场, 黄金 3 秒, 前三秒, 钩子, 停滑, 完播率低, 开头没人看, opening line, scroll-stopper, hook ideas for TikTok Shop / 抖音 / Reels, or wants to rewrite a weak opening."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 3 秒钩子脚本 · 3-Second Hook

前 3 秒决定划不划走。这个 skill 只做一件事：**给同一个商品写 6–10 个不同类型的开场**，每个都有台词、第一帧画面、花字，直接拿去 A/B。需要的话，再用极光 AI 把 Top 3 的第一帧画面出成图。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-hook-3s-script/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-hook-3s-script 给这个保温杯写 8 个前三秒开场，标出推荐 Top 3
给我的筋膜枪写 6 个英文 TikTok 开头，美区用户，口语一点
这条视频完播率很低，帮我把开头重写，再把前 3 个开头的首帧图出出来
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品 | 是 | 是什么、给谁用（人群 + 场景） |
| 真实卖点 | 是 | 1–3 个用户确认过的事实。数字、测试结果只能用这些 |
| 平台与语言 | 否 | TikTok Shop / 抖音 / Reels…；中文 / 英文 / 双语。默认中文 |
| 补充 | 否 | 差评里的痛点、竞品常见说法、已有素材（图 / 视频） |
| 商品图 | 出首帧图时 | 白底图或清晰实拍，用作参考图保证商品不走样 |

## 步骤

1. **找最痛的场景**：从「用户什么时候会烦」出发，不从「产品多好」出发。
2. **每种钩子类型各写 1 条**（下表 9 种基础类型 + 7 个高完播角度），从 [references/hooks-library.md](references/hooks-library.md) 的 100 条公式里挑合适的填。中文 ≤18 字（约 4–5 字/秒），英文 ≤10 词。
3. **配第一帧**：第一帧必须出现商品或痛点画面，不要 Logo 片头。
4. **配花字**：≤10 字，是台词的「标题版」，不逐字重复。
5. **合规自检**（见清单），删掉无法证明的说法。
6. **输出**：表格 + 推荐 Top 3 + 一句话理由。Top 3 要来自不同类型，最好一条停滑类 + 一条留存类。
7. **可选：出首帧图**（扣积分，先报价）。见下文「用极光 AI 出首帧图」。
8. **接下游**：选定的钩子写进 `storyboard.json` 第一镜（`jiguang-selling-point-storyboard`），或作为复刻时「换钩子」的指令（`jiguang-viral-remake` B 模式）。

## 钩子类型

| 类型 | 公式 | 示例（虚构保温杯） |
| --- | --- | --- |
| 痛点提问 | 你是不是也…？ | 冰水不到中午就变温了？ |
| 反差 | 看着像 A，其实 B | 看着像普通水杯，晚上还能倒出冰块 |
| 结果先行 | 先给结果画面，再解释 | （先拍晚上倒出冰块）这是早上装的冰 |
| 数字 | N 个 / N 秒 / N 小时 | 通勤包里放了 8 小时，一滴没漏 |
| 场景代入 | 当你在 X 的时候 | 健身完想喝口冰水的时候 |
| 错误示范 | 别再这样做了 | 别再往包里塞会漏的杯子了 |
| 对比 | 左边 vs 右边 | 左边普通杯，右边这只，同时装冰 |
| 第一人称安利 | 我…（只限真人真实体验，AI 人物 / AI 配音不能用） | 我换了三个杯子，最后留下这只 |
| 悬念 | 第 3 点关键 | 选保温杯看这 3 点，第 3 点很容易被忽略 |

示例里的「8 小时」「晚上还有冰」只有真的测过才能用。

### 高完播角度

| 角度 | 中文短例 | English |
| --- | --- | --- |
| 模式打断 | 先别划——你杯子里的冰，现在还在吗？ | Wait— is the ice in your bottle still there? |
| 限时 POV | 跟拍我通勤 8 小时，回家再打开这只杯 | Commute with me for 8 hours. We open it at home. |
| 对比锚点 | 左边普通杯、右边这只，同时装冰看谁先化 | Left: basic cup. Right: this one. Same ice. |
| 坦白 | 说实话，我以前也觉得保温杯都差不多 | Honest take: I thought all bottles were the same. |
| 趋势借势 | 最近都在问「保冰」——我只看一点 | Everyone's asking about ice retention—I check one thing. |
| Stop scrolling if… | 还在用会出汗的杯子？停一下看这个盖 | Stop scrolling if your bottle sweats through your bag. |
| Nobody talks about… | 没人说的点：漏水多半不是杯身，是盖 | Nobody talks about this: leaks are usually the lid. |

写法提示：模式打断前 5 个字要「不像广告」；限时 POV 必须真能拍到时间跨度；对比锚点用「普通款」不点名竞品；坦白后半句立刻接可证明的卖点；趋势借势只借话题不借版权素材。

## 输出表格

| 编号 | 钩子类型 | 台词（≤18 字） | 第一帧画面 | 花字（≤10 字） | 风险词检查 |
| --- | --- | --- | --- | --- | --- |
| 1 | 痛点提问 | 冰水不到中午就变温了？ | 户外手拿杯，杯壁挂水珠 | 冰水撑不到中午？ | 无 |

最后写：**推荐 Top 3**：#x（理由）、#y（理由）、#z（理由）。

## 提示词骨架（交给任意大模型批量写）

```text
你是电商短视频编导。为下面的商品写 8 个前 3 秒开场，每个用不同钩子类型。
商品：{商品名 + 一句话}
人群与场景：{谁，在什么时候用}
真实卖点（只能用这些，不编数据）：{卖点1}；{卖点2}；{卖点3}
平台：{TikTok Shop / 抖音}，语言：{中文}
输出表格列：编号 | 钩子类型 | 台词（≤18字）| 第一帧画面 | 花字（≤10字）| 风险词检查
最后给推荐 Top 3 及理由。禁止：最、第一、顶级、国家级、100%、根治 等绝对化或无法证明的说法；不点名竞品。
```

英文：语言行换成 `Language: English (US), ≤10 words per line, casual creator tone`。

## 用极光 AI 出首帧图（可选）

把 Top 3 的「第一帧画面」变成竖版图片，方便直接做开头镜头、图生视频或封面 A/B。

1. 查图片模型（不扣费）：`python3 scripts/jiguang.py models --type image`，挑支持参考图、比例有 9:16 的模型（例如 `gpt-image-2.6`、`nano-banana-2.1`、`seedream-5.5`，以 models 返回为准）。
2. 每个首帧写一条提示词：`{场景} + {商品，与参考图完全一致} + {动作/状态} + {光线} + 竖版 9:16 构图，画面里不出现文字和 Logo`。花字留到后期加，别让模型写字。
3. 写成 `jobs.json`，一次预览 3 张的总价：

   ```json
   [
     {"name": "hook-1", "model": "<图片模型 id>", "prompt": "户外阳光下，一只手握着与参考图完全一致的保温杯，杯壁挂满水珠……竖版 9:16，不出现任何文字",
      "images": ["./product/white.jpg"], "params": {"aspect_ratio": "9:16"}},
     {"name": "hook-2", "model": "<图片模型 id>", "prompt": "……", "images": ["./product/white.jpg"], "params": {"aspect_ratio": "9:16"}},
     {"name": "hook-3", "model": "<图片模型 id>", "prompt": "……", "images": ["./product/white.jpg"], "params": {"aspect_ratio": "9:16"}}
   ]
   ```

   ```bash
   python3 scripts/jiguang.py batch jobs.json                                   # 预览数量和总价
   python3 scripts/jiguang.py batch jobs.json --yes --wait --download out/hooks  # 用户确认后
   ```

   `images` 里的本地路径相对于 jobs.json 所在目录；网络图片链接直接写。
4. 想让首帧动起来：交给 `jiguang-image-to-video`。

## 调用极光 AI

| 做什么 | 命令行（本目录 `scripts/jiguang.py`） | MCP 工具（已配置 `ai-media` 时） |
| --- | --- | --- |
| 检查 Key | `python3 scripts/jiguang.py check` | `list_image_models` |
| 查图片模型 | `python3 scripts/jiguang.py models --type image` | `list_image_models` |
| 单张出图 | `python3 scripts/jiguang.py generate --model <id> --prompt-file p.txt --image ./product/white.jpg --param aspect_ratio=9:16 [--yes --wait --download out/hooks]` | `create_image_generation`（`confirmed: true` + 固定 `idempotency_key`）→ `get_generation` |
| 批量出图 | `python3 scripts/jiguang.py batch jobs.json [--yes --wait --download out/hooks]` | 逐个创建 |

- 不带 `--yes` 只预览报价。批量一定先告诉用户张数和总价。
- 没有 Key：请用户到 <https://vi.91jiguang.com/developer> 创建，再运行 `python3 scripts/jiguang.py set-key`。
- 同一条命令重跑不会重复扣费；同一提示词想再出一版加 `--variant 2`（batch 里写 `"variant": 2`）。

## 检查清单

- [ ] 3 秒内能说完（中文 ≤18 字 / 英文 ≤10 词）
- [ ] 第一帧就有商品或痛点，不放 Logo 片头
- [ ] 花字 ≤10 字，不和台词逐字重复
- [ ] 数字、效果都有真实依据；没有绝对化用语
- [ ] 不点名贬低竞品；对比用「普通款」
- [ ] 至少 3 种不同类型；Top 3 有停滑类也有留存类
- [ ] 出首帧图前报了价；图里没有模型乱写的文字

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 3 秒说不完 | 删形容词，只留「场景 + 痛点」 |
| 像广告，被划走 | 改成提问或场景开头（真人出镜时可以用第一人称）；品牌名挪到第 2 镜 |
| 用了没法证明的数字 | 换成看得见的演示（倒冰块）代替口头数字 |
| 几版都很像 | 强制每版不同类型，并换第一帧画面 |
| 首帧图里商品变了 | 参考图换清晰白底图；提示词写「与参考图完全一致」，减少对商品外观的描述 |
| 首帧图里有乱码文字 | 提示词加「画面中不出现任何文字」，花字后期加 |

## 致谢

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）：`hook-3s-script` 的钩子类型表、高完播角度与输出格式
- [rediumvex/viral-hooks-skill](https://github.com/rediumvex/viral-hooks-skill)（MIT）：10 类心理触发的钩子公式库，本仓库改编为中文带货版（`references/hooks-library.md`）和「停滑 + 留存」搭配原则
