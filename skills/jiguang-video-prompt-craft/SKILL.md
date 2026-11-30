---
name: jiguang-video-prompt-craft
description: "视频提示词写法：把带货想法写成视频模型听得懂的提示词——一条 15 秒多镜头时间轴、单镜头图生视频、参考图分工（哪张是商品、哪张是人物、哪张是场景）、运镜 / 光线 / 声音词表、商品一致性锁、先给 3 个方案卡再出终稿，以及带货、开箱、高级质感、门店场景引流、热点视觉化等模板。模型中立，参数以极光 models 返回为准。Use when the user says 视频提示词, 写提示词, 分镜提示词, Seedance 提示词, 即梦提示词, Veo prompt, Wan prompt, 镜头脚本, 时间轴脚本, 一镜到底, 运镜怎么写, 提示词优化, 视频生成没效果, 商品变形, video prompt, prompt engineering for video, shot prompt, multi-shot prompt, camera movement prompt, image-to-video prompt."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 视频提示词写法 · Video Prompt Craft

同一个想法，提示词写得好不好，出片差别很大。本 skill 只管一件事：**把带货想法写成视频模型能稳定执行的提示词**，写好之后用极光 AI 出片。

和其他 skill 的分工：单张图做成 3–6 秒镜头看 `jiguang-image-to-video`；整条视频的卖点分镜看 `jiguang-selling-point-storyboard`；照着爆款写镜头看 `jiguang-viral-remake`。这里讲的是**提示词本身怎么写**，它们都可以用。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-video-prompt-craft/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-video-prompt-craft 给这款便携榨汁杯写一条 15 秒带货提示词，商品图 ./cup.jpg
我的提示词出来商品总变形，帮我改：{粘贴提示词}
给我的咖啡店写 3 个门店引流视频方向，选一个出终稿
```

## 交互方式：先 3 个方案卡，再出终稿

不要一上来就写一大段。先给 3 个**打法不同**的方案卡，用户选了再写终稿：

```text
方案 A｜{打法名：痛点爆破 / 真香反转 / 身份代入 / 前后对比 / 轻剧情 / 开箱 ASMR / 高级质感}
切口：{用哪个卖点切入}
情绪：{惊讶 / 真香 / 反差 / 爽感 / 安心}
一句话画面：{观众一眼能看懂的画面}
风险：{低 / 中 / 高 + 一句话，例如「需要两个人物，一致性风险中」}
```

规则：三个方案打法不能重复；至少一个走冲突或反差，至少一个走生活场景代入。用户说「批量」「矩阵」时，先出角度矩阵（场景 × 人群 × 痛点 × 情绪），确认后每批 5 条。

## 写作十条

1. **动作写物理过程，不写空词。** 「冰块落进杯里溅起水花」好过「展示保冷效果」；「拇指按下按钮、刀头开始转」好过「使用产品」。
2. **一镜一个主动作、一个运镜。** 同时推 + 摇 + 环绕，模型容易崩。
3. **商品每次出现都重复关键外观。** 模型不记得前文：颜色、材质、形状、Logo 位置每镜都写（或写「与参考图中的商品完全一致」）。
4. **图生视频只写变化。** 参考图已经有的外观和场景不要重新描述，否则模型会「重画」商品；只写动作、运镜、光线变化。
5. **参考图要分工。** 按 `--image` 的顺序，在提示词里写清「第 1 张参考图是商品，第 2 张是人物，第 3 张是场景」，并说明谁做什么。
6. **约束写成正向句。** 多数模型没有负面提示词参数：写「画面中不出现任何文字」，不要只写「no text」。
7. **最关键的画面放在 60–80% 处。** 15 秒的视频，效果揭晓放在 10–13 秒；结尾留 2–3 秒给 CTA。
8. **台词短。** 每句不超过 15 个中文字或 12 个英文单词；15 秒视频总台词 50–70 个中文字。
9. **不写价格数字、Logo、水印、别人的品牌。** 价格会变，后期加字幕更安全。
10. **中英两版都备着。** 中文训练为主的模型（如 Seedance 系列）用中文更稳，其他模型英文更稳；不确定就两版都写，先各出一条短的试。

## 两种写法

### A. 整条一次生成（多镜头时间轴）

适合支持 10–15 秒、能在一条里切镜头的模型。参考 [references/templates.md](references/templates.md) 第一节：

```text
竖屏 9:16，15 秒，{风格}，{色调}
参考图分工：第 1 张是商品（{名称 + 颜色 + 材质 + 形状}），第 2 张是人物（{外观}）。

【0–2 秒】画面：{50–80 字}　台词：{角色（情绪）："台词"}　声音：{环境音 + 音效}
【2–5 秒】画面：…
【5–10 秒】画面：…
【10–13 秒】画面：{效果揭晓，最关键的画面}
【13–15 秒】画面：{商品特写 + 自然的 CTA 动作}

整体：{一镜到底 / 最多切换 2 次}
要求：商品形状、颜色、Logo 与第 1 张参考图完全一致；画面中不出现任何文字、Logo、水印；手部自然。
```

### B. 分镜头生成再拼接

适合商品要求严格、或模型时长短的情况：每镜 3–6 秒单独出，再交给 `jiguang-video-assemble` 拼。每镜用「主体 + 动作 + 运镜 + 光线 + 约束」五段，详见 `jiguang-image-to-video` 的模板。

两种怎么选：商品细节要求高（Logo、文字、结构复杂）→ B；要连贯的人物表演和口播 → A；拿不准就先用 A 出一条最短的试。

## 词表

运镜、光线、声音、调色的中英对照词表见 [references/vocabulary.md](references/vocabulary.md)。最常用的：

| 想要 | 写法 |
| --- | --- |
| 商品亮相 | 缓慢推近 / slow push-in |
| 从细节到全貌 | 特写开始，镜头稳稳拉远 / pull-back reveal |
| 360 展示 | 环绕 30–90 度 / orbit around the product |
| 钩子开场 | 0.3 秒快速推近 / snap zoom |
| 使用过程 | 跟拍手部 / tracking shot following the hand |
| 手机实拍感 | 手持轻微晃动，自拍角度 / handheld, slight shake |
| 高级质感 | 极慢推近、单一光源、大面积留白 / extremely slow push-in, single key light, negative space |

## 调用极光 AI

```bash
# 1. 看模型能做什么（不扣费）：时长、比例、mode、参考图上限、提示词字节上限
python3 scripts/jiguang.py models --type video
python3 scripts/jiguang.py model <视频模型 id>

# 2. 预览报价（不扣费）：提示词放文件里，长度超限会直接提示
python3 scripts/jiguang.py generate --model <视频模型 id> --prompt-file prompt.txt \
  --image ./product/white.jpg --param mode=reference --param duration=15 --param aspect_ratio=9:16

# 3. 用户确认价格后，同一条命令末尾加：
#    --yes --wait --download out/ --name take1

# 4. 同一个方案比较 2–3 个模型：写 jobs.json 用 batch，先预览总价
python3 scripts/jiguang.py batch jobs.json
```

- 参数名和取值以 `model <id>` 返回为准；没有 `mode` 参数的模型不要传 `mode`；带参考图时 `mode` 选 `reference` 或 `first-frame`，`text-to-video` 不收图；`first-frame` 只收 1 张图，传 2 张以上（例如首帧 + 商品图）只能选 `reference`。
- 提示词按 UTF-8 字节计算长度上限（`model <id>` 里的 `max_bytes`），中文一个字约 3 字节。
- 商用成片避开名称带「有水印」的模型，或先告诉用户。
- 同样的命令重跑不会重复扣费；同一提示词想要另一版结果才加 `--variant 2`。
- 已配置 `ai-media` MCP 时用 `create_video_generation`（`confirmed: true` + 固定 `idempotency_key`）→ `get_generation`。

## 合规

- 不仿冒真实人物的长相、声音、名字，热点视频也一样；人物一律用虚构外观描述。
- 写实 AI 人物按平台和目标市场要求标注 AI 生成；AI 人物不讲「我用了」「我试了一个月」这类亲身经历，口播用描述句或提问。
- 商业推广内容按平台要求开启商业内容 / 广告标识，不伪装成没有利益关系的普通用户分享。
- 不写没证实的效果（「一夜祛斑」「瘦 10 斤」）；效果画面只示意用户实测过的结论。
- 不出现别人的品牌、Logo、水印；不用「最、第一、100%」。
- 不写低俗擦边的动作和措辞；人物吸引力服务于商品或场景。
- 不碰政治敏感、灾难事故、负面社会事件做热点。

## 检查清单

- [ ] 给过 3 个方案卡，用户选定后才写终稿
- [ ] 每个动作写的是物理过程；一镜一个主动作一个运镜
- [ ] 参考图分工写清楚；商品每次出现都有外观描述或「与参考图一致」
- [ ] 效果揭晓在 60–80% 处，结尾有 CTA
- [ ] 没有价格数字、Logo、水印、他人品牌、真实人物
- [ ] 模型参数来自 `model <id>`；扣费前已预览报价并得到同意

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 商品被「重画」、变形 | 图生视频删掉外观描述，只写变化；商品图作为参考图；减少商品自身的动作，改成镜头动 |
| 运镜没生效 | 把运镜词放到这一镜的开头；只保留一个运镜 |
| 动作太夸张、画面抖 | 加「缓慢、轻微、平稳」；缩短这一镜的描述 |
| 人物每镜换脸 | 人物图作为参考图；人物外观描述逐字复用；多镜头用一条整体生成 |
| 生成了乱码文字 | 写「画面中不出现任何文字」；字幕后期加 |
| 15 秒里塞不下 | 删到 2 个卖点；台词缩短；或改成分镜头生成再拼接 |
| 提示词超长被拒 | 删形容词，只留动作和必要外观；或换 `max_bytes` 更大的模型 |

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，模型调用改为极光 AI，去掉了对特定平台的绑定和真人仿冒类玩法：

- [rediumvex/ai-video-generator-claude](https://github.com/rediumvex/ai-video-generator-claude)（MIT，Copyright (c) 2026 Roman Knox）：钩子开场的运镜库、光线预设、声音分层、高级质感的慢运镜与调色、各类整条示例提示词的结构（`skills/01-viral-hook`、`skills/06-luxury-aesthetic`、`skills/07-before-after` 等）
- [11Yuxuanyang/seedance-viral-forge](https://github.com/11Yuxuanyang/seedance-viral-forge)（MIT，Copyright (c) 2026 Yuxuanyang）：先 3 个方案卡再出终稿的交互、带货 15 秒时间轴格式、动作写物理机制、重复关键外观、批量矩阵、门店场景引流与热点视觉化模板（`shared/SEEDANCE_BASELINE.md`、`skills/通用场景`、`skills/跳舞`、`skills/热梗`）
- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT，Copyright (c) 2026 xianyu110）：模型中立的通用骨架、图生视频只写变化、正向约束写法（`skills/multi-model-shot-prompts`）
