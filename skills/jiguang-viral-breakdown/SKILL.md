---
name: jiguang-viral-breakdown
description: "爆款拆解：把一条别人的爆款带货短视频（本地 MP4）交给极光 AI 拆解（0.38 积分，失败退回），整理成 8 维拆解表、5-beat 时间轴、可复用/不可复用清单和镜头级拉片表，供复刻、写钩子、做分镜用；没有视频文件时按转写或口述手工拆（不扣费）。Use when the user says 爆款拆解, 拆解视频, 拉片, 对标视频, 分析爆款, 这条为什么爆, 竞品视频分析, 拆一下这个 TikTok/抖音, viral video breakdown, analyze this viral video, shot-by-shot, teardown, why did this video go viral."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 爆款拆解 · Viral Video Breakdown

丢一条爆款带货视频，拆出**能复用的骨架**：钩子怎么写、节奏怎么排、卖点怎么证明、哪些能抄结构、哪些绝对不能碰。拆完可以直接交给 `jiguang-viral-remake` 换成自己的商品出片。

拆的是结构和方法，不是为了照搬画面、配乐、台词原文。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-viral-breakdown/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-viral-breakdown 拆一下 ./对标/保温杯爆款.mp4，告诉我为什么爆、哪些能复用
把这 3 条竞品视频都拆了，对比它们的钩子和节奏有什么共同点
我只有这条 TikTok 的文案和大概画面，帮我按爆款模板手工拆一下
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 原片 | 是（二选一） | 本地 MP4，≤20MB、≤60 秒。超长先截取，见「常见问题」 |
| 转写 / 口述结构 | 是（二选一） | 没有视频文件时：用户粘贴的口播文字、字幕，或口述「开头拍了什么、中间怎么演示、结尾说什么」 |
| 拆解目的 | 否 | 复刻出片 / 学钩子 / 做选题 / 竞品对比。决定输出详略 |
| 自己的商品 | 否 | 有的话，拆完顺手给「映射建议」 |

**只有链接、没有文件时**：不要自己去爬抖音 / TikTok / 小红书，也不要绕过平台限制下载。请用户自己用平台的保存功能或录屏得到 MP4，或者贴转写 / 口述结构，走下面的「手工拆解」。

## 步骤

1. **确认素材**：本地 MP4 → 走「极光拆解」；只有文字 → 走「手工拆解」。多条视频逐条拆，最后再做横向对比。
2. **极光拆解（扣 0.38 积分/条）**：
   1. 先预览：`python3 scripts/jiguang.py breakdown 原片.mp4 --name "保温杯爆款"`，把「扣 0.38 积分、失败退回」告诉用户。
   2. 用户同意后：`python3 scripts/jiguang.py breakdown 原片.mp4 --name "保温杯爆款" --yes --wait --out out/breakdown/保温杯`
   3. 一般 30–90 秒完成。得到 `out/breakdown/保温杯.json`（结构化结果）和 `.md`（可直接给用户看的拆解稿），记下 `brk_` 编号，复刻要用。
3. **整理成标准拆解**：用 `result` 的字段填下面的 8 维表、5-beat 时间轴、可复用清单和拉片表（字段对应见 [references/breakdown-template.md](references/breakdown-template.md)）。`audio_heard=false` 表示这次只看了画面没听到声音，口播为空不代表原片不说话，要写进「限制」。
4. **标红不可复用**：品牌专属梗、原片画面 / 配乐 / 花字原句 / 口播原文、无法证明的销量和认证 → 全部列进不可复用清单。
5. **给结论**：一段话说清「这条靠什么留人、靠什么转化」，再给 2–3 条可落地的复刻建议。
6. **下一步**：要出片 → `jiguang-viral-remake`（带上 `brk_` 编号）；只想要开头 → `jiguang-hook-3s-script`；要自己排镜头 → `jiguang-selling-point-storyboard`。

## 8 维拆解

| # | 维度 | 记什么 | 对应极光结果字段 |
| --- | --- | --- | --- |
| 1 | 钩子类型 | 痛点提问 / 反差 / 结果先行 / 数字 / 场景代入 / 错误示范 / 对比 / 第一人称 / 悬念 | `hook_type`、`hook`、`hook_line` |
| 2 | 前 3 秒画面 | 第一帧是什么、商品是否出现、有无花字 | `segments[0].visual`、`subtitle` |
| 3 | 节拍时间轴 | 5-beat：Hook → Problem → Solution → Proof → CTA | `segments[].start/end/role` |
| 4 | 情绪温度 | 吐槽 / 安利 / 冷静测评 / 紧迫感 / 轻松 | `voice`、`pacing` |
| 5 | 花字 / 字幕节奏 | 关键词何时弹出、是否分句、高亮词 | `text_style`、`segments[].subtitle` |
| 6 | 证明方式 | 演示 / 对比 / 细节特写 / 使用场景 / 口播数字 | `selling_points[].evidence` |
| 7 | CTA 形态 | 点小黄车 / 搜同款 / 评论区 / 关注 | `cta` |
| 8 | 可复用 vs 不可复用 | 骨架✅；品牌梗、原画面配乐台词、未证实数据❌ | `reusable_structure`、`remake_tips` |

### 5-beat 节拍（默认 15 秒）

```text
Hook (0–3s)      停住划走：场景 + 痛点 / 反差
Problem (3–5s)   放大痛点或旧方案失败（可与 Hook 合并）
Solution (5–8s)  商品亮相 + 一句话说清是什么
Proof (8–13s)    1–2 个看得见的证明（演示 / 对比 / 细节）
CTA (13–15s+)    行动号召，留足 3 秒方便点击
```

原片不一定是 5 段：按 `segments[].role` 归并到这 5 个作用里，缺哪段就写「无」，这本身就是拆解结论。

## 手工拆解（没有视频文件，不扣费）

按同一套模板，由你根据用户给的转写 / 口述来拆：

1. 把用户给的内容按时间顺序切成段落，每段标作用（钩子 / 痛点 / 卖点 / 演示 / CTA）。
2. 能确定的才写时间码；不确定就写「约 0–3 秒」并在「限制」里注明「根据口述重建，非逐帧」。
3. 8 维表、可复用清单照填；拉片表用压缩版。
4. 结论里写明置信度（高 / 中 / 低）。建议用户拿到 MP4 后再跑一次极光拆解。

## 输出模板

```markdown
## 爆款拆解 · {原片名称}

**一句话判断**：{靠什么留人 + 靠什么转化}
**基本信息**：{时长} · {市场/语言} · {品类} · {形式：口播/试穿/开箱/演示} · 提取方式：{极光拆解 brk_xxx / 手工} · 置信度：{高/中/低}
**限制**：{没听到声音 / 根据口述重建 / …}

### 8 维拆解
| 维度 | 原片 | 可复用？ |
| --- | --- | --- |
| 钩子类型 | … | ✅ 类型 / ❌ 原句 |
| … | … | … |

### 5-beat 时间轴
| 节拍 | 时间 | 画面 | 口播（中文意思） | 作用 |
| --- | --- | --- | --- | --- |

### 镜头级拉片（压缩版）
| 镜号 | 时间码 | 画面/动作 | 景别/运镜 | 台词/字幕摘要 | 情绪作用 | 叙事作用 | 可复用生成提示 |
| --- | --- | --- | --- | --- | --- | --- | --- |

### 可复用 / 不可复用
- ✅ 结构、节奏、证明类型、镜头作用、变量槽：…
- ❌ 原画面、配乐、口播原文、花字原句、品牌梗、未证实数据：…

### 复刻建议
1. …
```

需要给后续 Agent 读的机器格式时，再额外存一份 `brief.json`，字段见 [references/breakdown-template.md](references/breakdown-template.md)。

## 调用极光 AI

| 做什么 | 命令行（本目录 `scripts/jiguang.py`） | MCP 工具（已配置 `ai-media` 时） |
| --- | --- | --- |
| 检查 Key | `python3 scripts/jiguang.py check` | `list_video_models` 能返回即可 |
| 预览报价 | `python3 scripts/jiguang.py breakdown 原片.mp4` | — |
| 提交拆解 | `python3 scripts/jiguang.py breakdown 原片.mp4 --name 名称 --yes --wait --out out/breakdown/名称` | `prepare_video_upload` 上传 → `create_viral_breakdown`（`confirmed: true`） |
| 查结果 | `python3 scripts/jiguang.py breakdown-get brk_123 --wait --out out/breakdown/名称` | `get_viral_breakdown` |
| 最近拆解 | `python3 scripts/jiguang.py breakdowns` | `list_viral_breakdowns` |

- 没有 Key：请用户到 <https://vi.91jiguang.com/developer> 创建 API Key，再运行 `python3 scripts/jiguang.py set-key`。不要索要账号密码，不要把 Key 写进项目文件。
- 同一条命令重跑不会重复扣费（按内容生成幂等键）；超时就用 `breakdown-get` 查原来的 `brk_`，不要重新提交。
- 拆解记录在极光 AI 网页的「爆款拆解」里也能看到。

## 检查清单

- [ ] 原片 ≤20MB、≤60 秒、MP4；扣费前告诉了用户 0.38 积分
- [ ] 8 维齐全；5-beat 每段都有结论（没有就写「无」）
- [ ] 不可复用项已标红；没有把原片台词原文当成「可复用」
- [ ] 写了提取方式、置信度和限制（尤其 `audio_heard=false`）
- [ ] 记下了 `brk_` 编号，结果已存到本地

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 视频超过 60 秒 | `ffmpeg -i 原片.mp4 -t 60 -c copy cut.mp4`，或截取最有代表性的一段 |
| 文件超过 20MB | `ffmpeg -i 原片.mp4 -vf scale=-2:1280 -c:v libx264 -crf 28 -c:a aac small.mp4` |
| 不是 MP4（mov/webm） | `ffmpeg -i 原片.mov -c:v libx264 -c:a aac 原片.mp4` |
| 只有链接 | 请用户自己保存或录屏；或贴转写走手工拆解。不要爬平台 |
| 拆解失败 | 读失败原因告诉用户，积分已自动退回；换一段更清晰的视频再试 |
| 口播是空的 | 看 `audio_heard`：false 是没听到声音，请用户确认原片是否有口播，可补转写 |
| 用户想要「一模一样」 | 说明只复刻结构和节奏；原片画面、配乐、台词有版权，复刻时全部重写 |

## 效果示例

真实拆解输出：[breakdown.md](https://github.com/tk-jiguang/jiguang-ai-skills/blob/main/examples/viral-remake-demo/breakdown.md)

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）：`viral-remake` 的 8 维拆解与 5-beat 节拍
- [sharon-laicc/viral-video-decomposer](https://github.com/sharon-laicc/viral-video-decomposer)（MIT）：镜头级拉片表字段、提取方式与置信度、可复用/不可复用分离、JSON brief 结构
- [hongfamonvAI/hook-lab](https://github.com/hongfamonvAI/hook-lab)（MIT）：钩子拆解与「为什么能爆」的写法思路
