---
name: jiguang-benchmark-accounts
description: "对标账号与爆款选题：用户给出对标账号 / 爆款视频的链接、截图或后台导出数据，整理对标清单、给对标打分、拆出可复用的钩子和结构、建爆款选题库、按自己账号给选题打分、做我和对标的差距分析，最后给出下一条带货视频方案，再交给爆款拆解和复刻出片。TikTok Shop 带货优先，也适用抖音、快手、视频号、小红书。Use when the user says 找对标, 对标账号, 对标分析, 竞品账号, 同行账号, 爆款选题, 选题库, 选题评分, 这个选题能不能做, 我和对标差在哪, 下一条拍什么, 评论区需求, 账号诊断, benchmark accounts, competitor creators, find similar creators, content gap, topic ideas, what should I post next, TikTok Shop creator research."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 对标账号与爆款选题 · Benchmark Accounts

不是写一份「账号诊断报告」交差，而是从**真实的对标样本**里找出能复用的东西，落到**你下一条能拍的带货视频**上。

整条链路：整理对标 → 给对标打分 → 拆爆款钩子 → 建选题库并打分 → 差距分析 → 下一条视频方案 → 交给 `jiguang-viral-breakdown` 拆原片、`jiguang-viral-remake` 出片。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-benchmark-accounts/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-benchmark-accounts 看看这 5 个 TikTok 卖保温杯的账号（截图在 ./benchmarks/），哪几个值得对标
我卖筋膜枪，这是我近 10 条视频的后台导出表和 3 个同行爆款链接，帮我排一个下周选题
这个选题「办公室午休颈枕测评」能不能做？我的账号是美区居家好物号
```

## 数据从哪来（只用用户给的）

本 skill **不爬取任何平台数据**，也不调用第三方付费数据接口。只分析用户提供的：

| 数据 | 用户怎么给 | 用来做什么 |
| --- | --- | --- |
| 对标账号 | 主页链接 + 主页截图（粉丝数、简介、近期作品列表） | 对标清单、对标打分 |
| 爆款作品 | 作品链接 + 截图（播放、点赞、评论、分享）；最好附本地 MP4 | 拆钩子、拆结构；MP4 交给 `jiguang-viral-breakdown` |
| 评论区 | 评论截图或复制的文字 | 用户需求、选题机会 |
| 自己的账号 | 账号定位一句话 + 近 7–30 条作品数据（后台导出表或截图） | 选题评分、差距分析 |
| 商品资料 | 商品名、规格、用户确认的卖点、价格与活动 | 下一条视频方案 |

链接打不开或截图看不清时，标「依据不足」，不要假装看过。信息不完整就在结论开头写完整度：`完整` / `部分（缺 X）` / `仅基于我方数据`。

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 我的账号定位 | ✅ | 卖什么、卖给谁、在哪个平台和市场（例：美区 TikTok Shop 居家收纳） |
| 对标样本 | ✅ | 至少 3 个账号或 3 条爆款；少于 3 个就只能给「初步判断」 |
| 我的作品数据 | 建议 | 有了才能做差距分析和选题评分；没有就只给对标结论 |
| 商品资料 | 写方案时 | 卖点只用用户确认过的，不编参数和效果 |

## 步骤

1. **定位先行**：用一句话复述用户的账号定位（平台、市场、品类、人群、内容形式）。定位模糊（简介空、内容跨 4 个以上不相关品类、作品少于 10 条）时，先在开头提示「定位风险」。
2. **整理对标清单**：每个对标记下平台、粉丝量、近 30 天发布数、代表作品数据、内容母题、带货方式（挂车 / 橱窗 / 直播切片）。
3. **给对标打分（满分 100）**，分出「核心对标 / 学习型对标 / 暂不对标」，评分表见 [references/scoring.md](references/scoring.md)。体量参考：粉丝是你的 1–10 倍最好学；官方蓝 V、偶发百万爆款、靠团队和颜值撑起来的，学不来就降级。
4. **让用户勾选 3–5 个**进入下一步，没勾的不拆。
5. **拆爆款（每条 4 维钩子 + 结构）**：视觉钩、文字钩、口播钩、剧情钩，标出主驱动力（哪一维占比最大）；再写骨架、商品露出时机、证明方式、CTA、可复用 / 不可复用。模板见 [references/crack-template.md](references/crack-template.md)。有原片 MP4 的，用 `jiguang-viral-breakdown` 拆得更细（扣积分，先报价）。
6. **建选题库**：从「爆款共性 + 评论区需求」里提炼选题，每条写清：来自哪个需求、用哪种带货配方、为什么适合你。评论区怎么转成选题见 [references/scoring.md](references/scoring.md)。
7. **选题打分（满分 100）**：按你的账号来评，不是按全网流量。80 分以上优先做，65–79 改角度再做，65 以下先放。
8. **差距分析**（有你的作品数据时）：同一机制在对标至少 2 条爆款里重复出现、你的低播放作品里没有，才算「该补的差距」。输出 `继续保持 / 从对标补齐 / 不要照抄`。
9. **下一条视频方案**：给 3 个标题、3 个封面大字、15 / 30 秒两版口播脚本、3–5 镜分镜、2 个 CTA，每一项都标「借了对标什么 + 改成了什么」。用户要直接出片 → 交给 `jiguang-viral-remake`（有对标原片）或 `jiguang-selling-point-storyboard` + `jiguang-image-to-video`（没有原片）。
10. **问一句再存**：要不要把这次拆出来的钩子存进 `./output/hooks-<平台>.md`？用户说要才追加，不自动存。

## 五种带货视频配方（选题落地时选一种）

| 配方 | 结构 | 适合 |
| --- | --- | --- |
| 问题解决 | 痛点场景 → 产品登场 → 使用过程 → 效果画面 → 价格 / CTA | 清洁、日用、个护、收纳 |
| 对比评测 | 两个并排 → 同时操作 → 差距特写 → 原理 → 价格锚点 | 家电、3C、功能型产品 |
| 场景种草 | 氛围场景 → 产品自然出现 → 使用瞬间 → 情绪 → 轻 CTA | 服饰、家居、香氛、零食 |
| 开箱试用 | 包装悬念 → 开箱 → 第一印象 → 上手 → 适合谁 | 新奇小物、数码、美妆新品 |
| 剧情带货 | 小冲突 → 产品解决 → 反转 → CTA | 有表演能力的达人 |

详细分镜模板见 [references/crack-template.md](references/crack-template.md)。

## 调用极光 AI

对标分析本身**不扣积分**。下面几步会调用极光：

| 做什么 | 命令行 | 说明 |
| --- | --- | --- |
| 拆一条对标原片 | `python3 scripts/jiguang.py breakdown ./对标/爆款1.mp4 --name 对标A-爆款1 --wait --out out/brk-a1` | 不加 `--yes` 只预览价格；用户确认后加 `--yes`（按拆解单价扣积分，失败自动退回） |
| 查已拆过的 | `python3 scripts/jiguang.py breakdowns` | 不扣费 |
| 照着对标给自己商品写镜头表 | `python3 scripts/jiguang.py clone-plan --breakdown brk_… --product-name … --selling-points-file selling.txt --wait --out out/plan` | 不扣积分，占每日改写次数；详见 `jiguang-viral-remake` |
| 出封面底图 | `python3 scripts/jiguang.py generate --model <图片模型> --prompt-file cover.txt --image ./product.jpg --param aspect_ratio=9:16` | 先预览报价，确认后加 `--yes --wait --download out/` |

- 已配置 `ai-media` MCP 时：拆解用 `create_viral_breakdown`（`confirmed: true`）→ `get_viral_breakdown`；改写用 `create_clone_plan` → `get_clone_plan`。
- 模型以 `python3 scripts/jiguang.py models --type image` 返回为准；出静态封面底图不要选标了【动图】的模型。
- 没有 Key：请用户到 <https://vi.91jiguang.com/developer> 创建，再运行 `python3 scripts/jiguang.py set-key`。不要索要账号密码。

## 原创与合规边界

- 只学**结构、节奏、选题角度、用户需求、封面信息层级**；不照抄对方标题、脚本、口播原文、画面、配乐。
- 别人评论里的个人经历不能变成你的经历；第一人称体验只能由真实用过商品的人来说，AI 人物、AI 配音不能讲「我用了」。
- 卖点、数字、效果只用用户确认过的；不编造销量、评分、认证、测试数据；不用「最、第一、100%」等绝对化用语；不点名贬低竞品。
- 平台指标阈值（完播率、点击率等）是行业经验值，不是平台规则，见 [references/scoring.md](references/scoring.md)；平台规则以官方最新说明为准。
- 对标原片只作分析用，不拿来当自己视频的素材。

## 输出模板

```markdown
# {账号定位一句话}：对标与下一条视频

> 完整度：{完整 / 部分（缺 X）}　样本：对标 {N} 个账号 / {M} 条爆款

## 对标清单
| 账号 | 平台 / 粉丝 | 近 30 天发布 | 代表作数据 | 母题 | 得分 | 类型 | 为什么是真对标 |

## 爆款拆解（已勾选 {K} 条）
（每条按 crack-template 的 4 维钩子 + 结构）

## 选题库
| # | 选题 | 来自哪个需求 | 配方 | 得分 | 建议 |

## 差距分析
| 差距 | 我 | 对标 | 怎么补 |
继续保持：… ／ 从对标补齐：… ／ 不要照抄：…

## 下一条视频方案
标题 ×3、封面大字 ×3、口播 15s / 30s、分镜 3–5 镜、CTA ×2（每项标注借了什么、改了什么）
```

## 检查清单

- [ ] 所有数据都来自用户提供的链接 / 截图 / 导出表，看不到的标了「依据不足」
- [ ] 对标至少 3 个，或已在开头说明是初步判断
- [ ] 对标有打分和分类，用户勾选后才拆
- [ ] 每条拆解有 4 维钩子、主驱动力、骨架、可复用 / 不可复用
- [ ] 选题按「我的账号」打分；差距分析至少有 2 条对标爆款支撑
- [ ] 方案里每一项标注「借了什么 + 改了什么」；卖点都来自用户
- [ ] 要调用极光扣费的步骤，已先预览报价并得到用户同意

## 常见问题

| 问题 | 处理 |
| --- | --- |
| 用户只给了账号名，没给链接和截图 | 请用户补主页截图和 3 条代表作截图；不要凭印象写 |
| 对标都是百万粉大号 | 降为「学习型对标」，再请用户补 2–3 个体量接近的账号 |
| 拆出来的东西和对标太像 | 换钩子类型或证明方式；标题、口播全部重写 |
| 想看对标的具体镜头 | 请用户用平台允许的方式拿到 MP4（自己账号的作品、已获授权的视频，或平台提供的下载功能；≤60 秒、≤20MB），用 `breakdown` 拆 |
| 用户没有作品数据 | 只给对标结论和选题库，差距分析标注「缺我方数据」 |
| 链接打不开 | 让用户截图；平台风控不是我们要绕过的东西 |

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，数据来源改为只用用户提供的资料，视频拆解和出片改为调用极光 AI：

- [JuneYaooo/social-account-doctor](https://github.com/JuneYaooo/social-account-doctor)（MIT，Copyright (c) 2026 JuneYaooo）：找对标 → 拆爆款 → 套自己的闭环、交付质量硬规则、对标体量与活跃度过滤、4 维钩子拆解、adapt 输出格式、带货指标与五种带货配方（`SKILL.md`、`references/commerce-metrics.md`、`references/product-video-framework.md`、`references/commerce-workflow.md`）
- [jiazhangan44-web/duibiao-chaijie-zhushou](https://github.com/jiazhangan44-web/duibiao-chaijie-zhushou)（MIT，Copyright (c) 2026 JuneYaooo）：find → crack → adapt → compose 四步流程与「先勾选再拆」的人工卡点
- [m11dh/self-media-workflow-skill](https://github.com/m11dh/self-media-workflow-skill)（MIT，Copyright (c) 2026 Liu Yan）：对标账号评分与分类、选题评分表、评论区需求转选题、差距分析与原创性边界（`01-competitor-analysis`、`02-topic-scoring`、`05-comment-insight-analysis`、`07-gap-analysis`）
