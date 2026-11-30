# Skill 编写规范

本仓库每个 skill 都要能单独复制使用，也要和其他 skill 串起来用。新增或修改 skill 时照这份规范写。

## 目录

```text
skills/<skill-name>/
├── SKILL.md            # 必须
├── references/*.md     # 可选：长表格、模板库、规格说明，SKILL.md 里按需引用
└── scripts/            # 由 tools/sync_scripts.py 从仓库根目录 scripts/ 同步，不要手改
```

- 目录名和 `name` 一律 `jiguang-` 开头、小写短横线，避免和用户装的其他同名 skill 冲突。
- 需要哪些脚本，在 `tools/sync_scripts.py` 的 `SKILL_SCRIPTS` 里登记，然后运行 `python3 tools/sync_scripts.py`。每个 skill 都带 `jiguang.py`。

## SKILL.md 头部

```yaml
---
name: jiguang-xxx
description: "中文一句话说清做什么、产出什么。Use when the user says 关键词1, 关键词2, English keyword … — 写全用户可能说的中英文说法，方便 Agent 匹配。"
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---
```

## 正文结构（按顺序，缺的可以省）

1. `# 中文名 · English Name`，一两句话说清价值
2. 引用行：`> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供`
3. `## 一句话用法`：给 Agent 的示例指令（text 代码块）
4. `## 输入`：表格，标出必填
5. `## 步骤`：编号步骤，写清楚什么时候必须停下来问用户
6. 方法部分（模板、规则表、提示词骨架），长的放 `references/`
7. `## 调用极光 AI`：具体命令（见下文）
8. `## 检查清单`
9. `## 常见问题`：问题 → 修复 表格
10. `## 致谢`：本 skill 参考或改编了哪些开源项目（仓库链接 + 许可证）

## 调用极光 AI 的规则

所有出图、出视频、拆解都走极光 AI。两种接法，Agent 有哪个用哪个：

| 做什么 | 命令行（skill 自带 `scripts/jiguang.py`） | MCP 工具（已配置 `ai-media` 时） |
| --- | --- | --- |
| 检查 Key | `python3 scripts/jiguang.py check` | `list_image_models` 能返回即可 |
| 查模型和价格 | `python3 scripts/jiguang.py models --type image` / `--type video` | `list_image_models` / `list_video_models` |
| 看一个模型的参数 | `python3 scripts/jiguang.py model <id>` | 同上返回里看 |
| 报价 | `python3 scripts/jiguang.py quote --model <id> --param k=v` | 按 `pricing.rules` 算 |
| 出图 / 出视频 | `python3 scripts/jiguang.py generate --model <id> --prompt-file p.txt --image <链接或本地图> --param k=v --yes --wait --download out/` | `create_image_generation` / `create_video_generation`（`confirmed: true` + 固定 `idempotency_key`）→ `get_generation` |
| 批量 | `python3 scripts/jiguang.py batch jobs.json --yes --wait --download out/` | 逐个创建 |
| 上传本地文件 | `generate` 会自动上传；单独用 `upload <文件>` | `prepare_image_upload` / `prepare_video_upload` |
| 爆款拆解 | `python3 scripts/jiguang.py breakdown 原片.mp4 --yes --wait --out out/breakdown` | `create_viral_breakdown` → `get_viral_breakdown` |
| 换品改写 | `python3 scripts/jiguang.py clone-plan --breakdown brk_… --product-name … --wait --out out/plan` | `create_clone_plan` → `get_clone_plan` |
| 改写结果出片 | `python3 scripts/jiguang.py render-plan out/plan.json --model <视频模型> --yes --wait --download out/` | 把 `result.generation.input` 传给 `create_video_generation` |
| 放进画布 | `python3 scripts/jiguang.py canvas --title … --generation gen_…` | `create_canvas` + `import_generation_to_canvas` |

必须遵守：

- **不写死模型和价格。** 每次先 `models` 查，按需求挑；静态商品图不选【动图】模型，商用成片避开「有水印」模型或先告知。可以举例（如 `gpt-image-2.6`、`nano-banana-2.1`、`seedream-5.5`、`seedance-2.0-fast`），但要写「以 models 返回为准」。
- **扣费前说清楚。** `generate` / `batch` / `breakdown` / `render-plan` 不带 `--yes` 只预览报价。先把模型、数量、预计积分告诉用户，用户同意再加 `--yes`。用户已经明确要的单张图可以直接出；批量和视频一定先确认。
- **重试不换幂等键。** 命令按「模型 + 提示词 + 最终参数 + 素材内容」生成幂等键，同样的命令重跑不会重复扣费（本地素材重新上传也一样）；报 `idempotency_conflict` 说明之前提交过，用 `list` 找原任务，不要加 `--variant`。只有用户要再出一版不同结果时才加 `--variant 2`。MCP 的 `idempotency_key` 按任务内容起固定名字，重试复用、要新版本才换。
- **报不出价不提交。** 预览显示「匹配不到价格」时换一组参数重新报价；脚本默认拒绝提交。
- **没有 Key 时**：请用户到 <https://vi.91jiguang.com/developer> 创建 API Key，然后让用户自己运行 `python3 scripts/jiguang.py set-key`（或把 Key 给你、你用管道写入）。不要索要账号密码，不要把 Key 写进项目文件。
- **参考图**：网络图片链接直接传 `--image`，不用上传；本地文件 `generate` 会自动上传（单个 ≤20MB）。
- **结果链接会过期**，交付时用 `--download` 存到本地，或提醒用户及时保存。
- 失败的任务积分自动退回，不要为了「补」重复提交。

## 内容规则

- 中文为主，description 里带英文触发词。
- 面向 TikTok Shop 卖家为主，同时覆盖亚马逊、Shopee、Temu、淘宝、抖音、小红书。平台规则只写来源项目里有的或公认的，并注明「以平台官方最新规则为准」，不编规格。
- 广告法与合规：不用「最、第一、顶级、100%、根治」等绝对化用语；不编造销量、评分、认证、测试数据；不贬低具名竞品；不出现他人品牌 Logo。
- 复刻爆款只迁移结构、节奏、证明方式，不照抄原片画面、配乐、台词原文。
- AI 生成的写实人物、场景按平台和目标市场要求标注；AI 人物不讲「我用了」这类亲身经历，不冒充真实买家或评价。
- 商业推广内容按平台要求开启商业内容 / 广告标识，不伪装成没有利益关系的普通用户分享。
- 不爬取平台数据；对标、竞品资料由用户提供（链接、截图、导出表、自己有权使用的视频）。
- 不推广任何第三方中转站或付费服务。
- 改编别人的内容要在 `## 致谢` 写明来源，并在仓库根目录 `THIRD_PARTY_NOTICES.md` 登记。只接受 MIT / Apache-2.0 等允许再分发的来源；没有许可证的仓库不能抄。
