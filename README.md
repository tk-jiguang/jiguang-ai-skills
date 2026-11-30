<div align="center">

# 极光 AI 电商 Skills

**15 个电商图片 / 视频 Agent Skills：爆款拆解复刻、主图视频、白底主图、主图套图、详情页、促销海报……**<br>
**装进 Claude Code / Codex / Cursor 等 Agent，一句话出图出视频；一个极光 AI Key 用遍 GPT-Image、Nano Banana、Seedream、Seedance、Veo、Wan。**

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-15-8b5cf6)](#-skill-列表)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-ready-d97757)](#-安装)
[![Codex](https://img.shields.io/badge/Codex-ready-111111)](#-安装)
[![Cursor](https://img.shields.io/badge/Cursor-ready-2563eb)](#-安装)
[![Python](https://img.shields.io/badge/Python-3.8%2B%20stdlib-3776ab)](scripts/jiguang.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[中文](#中文) · [English](README.en.md) · [Skill 列表](#-skill-列表) · [配置 Key](#-配置-key) · [致谢](#-致谢与许可)

```bash
npx skills add tk-jiguang/jiguang-ai-skills
```

</div>

---

## 中文

把电商卖家天天要做的图和视频，拆成 **15 个能单独安装的 Agent Skill**：先教 Agent 怎么策划（拆爆款、写钩子、排镜头、定主图套图），再由 [极光 AI](https://vi.91jiguang.com) 真的把图和视频生成出来，最后在本地剪成片、导出各平台规格。

- 🎬 **爆款复刻**：丢一条爆款带货视频 → 极光拆解出钩子、节奏、卖点、镜头表 → 换成你的商品重写镜头 → 直接出片。
- 🖼 **整套商品图**：一张商品照 → 白底主图、卖点 / 场景 / 细节 / 尺寸副图、模特上身、详情页长图、促销海报，整套风格统一。
- 🎞 **主图变视频**：商品图 → 图生视频镜头（商品一致性锁）→ 配音、字幕、BGM 本地自动剪成 9:16 成片。
- 🧠 **不写死模型**：每次先查极光实时模型和价格，按需求挑；扣费前先报价，确认后才提交；报不出价的不提交。
- 🔁 **重跑不重复扣费**：幂等键按「模型 + 提示词 + 参数 + 素材内容」计算，命令超时、网络断开后原样重跑，也不会建出第二个任务。
- 🧰 **零依赖调用**：`scripts/jiguang.py` 只用 Python 标准库，不用 pip install；已配置极光 MCP 的 Agent 也可以直接用 MCP 工具。
- ⚖️ **合规意识**：内置广告法绝对化用语检查、只写用户确认过的卖点、复刻只迁移结构不抄原片。

### 📦 安装

```bash
npx skills add tk-jiguang/jiguang-ai-skills            # 一行安装（skills CLI）
```

Claude Code 里也可以用插件市场：

```text
/plugin marketplace add tk-jiguang/jiguang-ai-skills
/plugin install jiguang-ai-skills@jiguang-ai-skills
```

手动安装（每个 skill 文件夹自带所需脚本，只复制需要的也行）：

```bash
git clone https://github.com/tk-jiguang/jiguang-ai-skills.git && cd jiguang-ai-skills
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/     # Claude Code（或项目内 .claude/skills/）
mkdir -p ~/.codex/skills  && cp -r skills/* ~/.codex/skills/      # Codex
mkdir -p .cursor/skills   && cp -r skills/* .cursor/skills/       # Cursor（项目内）
```

其他支持 `SKILL.md` 的 Agent，把 `skills/` 下的文件夹复制到它的 skills 目录即可。

### 🔑 配置 Key

1. 登录 [极光 AI 开发者中心](https://vi.91jiguang.com/developer)，创建 API Key（形如 `jg_live_...`）。
2. 在终端运行，粘贴 Key（输入不显示，保存在 `~/.config/jiguang/api_key`，权限 600）：

   ```bash
   python3 skills/jiguang-ai/scripts/jiguang.py set-key
   python3 skills/jiguang-ai/scripts/jiguang.py check      # 能列出模型数量就好了
   ```

   也可以设置环境变量 `JIGUANG_API_KEY`。
3. 已经在 Agent 里配置了极光 MCP（`https://vi.91jiguang.com/api/mcp`）的，也可以直接用 MCP 工具。

计费按积分：查模型、查任务、报价不扣积分；生成才扣，失败自动退回。实时价格见 [模型价格表](https://vi.91jiguang.com/model-pricing)，或运行 `jiguang.py models`。

### 🚀 对 Agent 这样说

```text
用 jiguang-viral-breakdown 拆这条爆款 ./viral.mp4，告诉我它为什么能爆
照着这条爆款给我的保温杯复刻一条 10 秒英文视频（jiguang-viral-remake），先给我看镜头表
用 jiguang-main-image-set 按 ./cup.jpg 做一套 TikTok Shop 主图：1 张白底 + 5 张副图，先报总价
把 out/main.png 做成 5 秒竖屏主图视频（jiguang-image-to-video）
用 jiguang-hook-3s-script 给这个保温杯写 8 个前三秒开场，标出推荐 Top 3
用 jiguang-video-assemble 把 storyboard.json 剪成片，再导出 TikTok 和抖音版本
```

### 🧭 流水线

```text
爆款视频 ─► jiguang-viral-breakdown ─► jiguang-viral-remake ─► 极光出片 ─┐
                                                                        │
商品照 ─► jiguang-white-bg-main-image ─► jiguang-main-image-set          │
   │       jiguang-lifestyle-scene · jiguang-model-try-on               │
   │       jiguang-detail-page · jiguang-promo-poster                   │
   │       jiguang-batch-image-edit（批量换背景 / 换色 / 翻译）           │
   │                                                                    ▼
   └─► jiguang-hook-3s-script ─► jiguang-selling-point-storyboard ─► storyboard.json
                 jiguang-image-to-video（图生视频镜头）───────────────┤
                                                                    ▼
                         jiguang-video-assemble（配音 + 字幕 + BGM + 拼接）─► MP4
                                                                    ▼
                         jiguang-platform-export（各平台规格 + 封面 A/B）
```

---

## 🧩 Skill 列表

**入口**

| Skill | 做什么 | 扣费 |
|---|---|---|
| [`jiguang-ai`](skills/jiguang-ai/SKILL.md) | 配置 Key、查模型和价格、报价、出图、图生视频、批量、放进极光画布。其他 skill 都用它的调用方式 | 按所选模型 |

**视频**

| Skill | 做什么 | 扣费 |
|---|---|---|
| [`jiguang-viral-breakdown`](skills/jiguang-viral-breakdown/SKILL.md) | **爆款拆解**：本地 MP4 → 钩子、5 段节奏、卖点证明、镜头级拉片、可复用 / 不可复用清单 | 0.38 积分 / 条 |
| [`jiguang-viral-remake`](skills/jiguang-viral-remake/SKILL.md) | **爆款复刻出片**：照着拆解给你的商品重写镜头表（保守 / 平衡 / 大胆，或只换商品和人），确认后出片 | 改写免费，出片按模型 |
| [`jiguang-hook-3s-script`](skills/jiguang-hook-3s-script/SKILL.md) | **3 秒钩子**：钩子公式库，一次出 6–10 版开场（台词 + 画面 + 花字），广告法自检 | 免费（出首帧图按模型） |
| [`jiguang-selling-point-storyboard`](skills/jiguang-selling-point-storyboard/SKILL.md) | **卖点分镜表**：15 / 30 / 60 秒结构，输出 storyboard.json 和每个镜头的出图 / 出视频提示词 | 免费（补素材按模型） |
| [`jiguang-image-to-video`](skills/jiguang-image-to-video/SKILL.md) | **主图转视频**：商品图 → 图生视频镜头，商品一致性锁，开箱 / 试穿 / 演示 / 对比镜头模板 | 按模型 |
| [`jiguang-video-assemble`](skills/jiguang-video-assemble/SKILL.md) | **本地成片**：极光片段 + 图片 → 配音、字幕花字、转场、BGM、响度标准化，多语言版本 | 免费（本地 ffmpeg） |
| [`jiguang-platform-export`](skills/jiguang-platform-export/SKILL.md) | **平台导出与封面**：TikTok Shop / 抖音 / 视频号 / 小红书 / 亚马逊规格，封面标题 A/B | 免费 |

**图片**

| Skill | 做什么 | 扣费 |
|---|---|---|
| [`jiguang-white-bg-main-image`](skills/jiguang-white-bg-main-image/SKILL.md) | **白底主图**：亚马逊 / TikTok Shop 等主图规则写进提示词，出图后自动检查白底、占比、尺寸 | 按模型 |
| [`jiguang-main-image-set`](skills/jiguang-main-image-set/SKILL.md) | **主图套图**：1 张白底首图 + 4–8 张副图，先定风格和文案再批量出，整套统一 | 按模型 × 张数 |
| [`jiguang-lifestyle-scene`](skills/jiguang-lifestyle-scene/SKILL.md) | **场景图**：按品类给场景，平铺、微距、氛围、居家户外，商品不变形 | 按模型 |
| [`jiguang-model-try-on`](skills/jiguang-model-try-on/SKILL.md) | **模特上身与多角度**：同一模特同一件衣服多角度一致，拼九宫格 | 按模型 |
| [`jiguang-detail-page`](skills/jiguang-detail-page/SKILL.md) | **详情页 / A+**：卖点信息图、尺寸图、对比图、模块化 A+，拼长图或切模块 | 按模型 |
| [`jiguang-promo-poster`](skills/jiguang-promo-poster/SKILL.md) | **促销海报与广告图**：大促 banner、TikTok / Meta 广告图、社媒封面，违禁词检查 | 按模型 |
| [`jiguang-batch-image-edit`](skills/jiguang-batch-image-edit/SKILL.md) | **批量改图**：一批商品图换背景、换色、节日化、图中文字翻译成目标市场语言 | 按模型 × 张数 |

---

## 🛠 命令行速查

每个 skill 自带 `scripts/jiguang.py`，也可以直接在仓库根目录用：

```bash
python3 scripts/jiguang.py models --type image                 # 查图片模型和价格（不扣费）
python3 scripts/jiguang.py quote --model <id> --param aspect_ratio=1:1
python3 scripts/jiguang.py generate --model <id> --prompt "..." --image ./cup.jpg   # 预览报价，不扣费
python3 scripts/jiguang.py generate --model <id> --prompt "..." --image ./cup.jpg --yes --wait --download out/
python3 scripts/jiguang.py batch jobs.json --yes --wait --download out/
python3 scripts/jiguang.py breakdown ./viral.mp4 --yes --wait --out out/brk
python3 scripts/jiguang.py clone-plan --breakdown brk_123 --product-name 保温杯 --seconds 10 --wait --out out/plan
python3 scripts/jiguang.py render-plan out/plan.json --model <视频模型> --yes --wait --download out/
```

本地成片、导出、白底检测、拼图脚本需要 `pip install -r requirements.txt` 和 ffmpeg（含 libass）。

## 🧪 测试

```bash
python3 tools/sync_scripts.py --check
python3 -m unittest discover -s tests -v      # 全部打本地模拟接口，不访问真实服务、不扣费
```

## 🔗 相关

- [极光 AI](https://vi.91jiguang.com)：TikTok 卖家的 AI 图片 / 视频创作工作台，网页里也能用同样的模型
- [ai-media-mcp](https://github.com/tk-jiguang/ai-media-mcp)：极光 AI 的远程 MCP 服务和 REST API 接入说明
- [Agent 接入指南](https://vi.91jiguang.com/api/v1/agent-guide.md)：给 Agent 读的最新接口说明

## 📜 致谢与许可

本仓库以 MIT 许可发布，© 2026 TK极光。

方法和结构参考、改编自以下 MIT 许可的开源项目，部分本地处理脚本原样收录，逐项说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)：

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)：仓库形态、视频流水线与本地成片脚本
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)：电商出图 skill 与白底检测、拼图脚本
- [motiful/product-shots](https://github.com/motiful/product-shots)：主图硬规则、A+ 模块、多角度身份锚点、广告图规则
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)：电商场景模板、整套风格锁、平台预检
- [sharon-laicc/viral-video-decomposer](https://github.com/sharon-laicc/viral-video-decomposer)：镜头级拉片与生产 brief
- [rediumvex/viral-hooks-skill](https://github.com/rediumvex/viral-hooks-skill)：钩子公式
- [yhhgongzuo/Main-Image-Design](https://github.com/yhhgongzuo/Main-Image-Design)：主图六件套策划流程
- [wangcanyu/daihuo-fanpai](https://github.com/wangcanyu/daihuo-fanpai)：带货复刻的模式划分
- [hongfamonvAI/hook-lab](https://github.com/hongfamonvAI/hook-lab)：钩子与脚本结构拆解思路

平台规则经常变化，上传前以各平台官方说明为准。商品图和视频中的卖点、数据须真实可证明。
