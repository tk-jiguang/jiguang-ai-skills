<div align="center">

# 极光 AI 电商 Skills

**23 个电商图片 / 视频 Agent Skills：对标账号、爆款拆解复刻、UGC 带货视频、主图视频、直播带货、白底主图、主图套图、详情页、投放素材裂变、上架前质检……**<br>
**装进 Claude Code / Codex / Cursor 等 Agent，一句话出图出视频；一个极光 AI Key 用遍 GPT-Image、Nano Banana、Seedream、Seedance、Veo、Wan。**

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-23-8b5cf6)](#-skill-列表)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-ready-d97757)](#-安装)
[![Codex](https://img.shields.io/badge/Codex-ready-111111)](#-安装)
[![Cursor](https://img.shields.io/badge/Cursor-ready-2563eb)](#-安装)
[![Python](https://img.shields.io/badge/Python-3.9%2B%20stdlib-3776ab)](scripts/jiguang.py)
[![test](https://github.com/tk-jiguang/jiguang-ai-skills/actions/workflows/test.yml/badge.svg)](https://github.com/tk-jiguang/jiguang-ai-skills/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[效果展示](#-效果展示) · [安装](#-安装) · [配置 Key](#-配置-key) · [Skill 列表](#-skill-列表) · [English](README.en.md) · [致谢](#-致谢与许可)

<table>
<tr>
<td align="center"><img src="docs/media/demo-zh.webp" width="250" alt="中文带货成片"><br><sub>中文配音版 · <a href="https://cdn.jsdelivr.net/gh/tk-jiguang/jiguang-ai-skills@main/docs/media/demo-zh.mp4">MP4</a></sub></td>
<td align="center"><img src="docs/media/demo-en.webp" width="250" alt="English demo"><br><sub>English voice-over · <a href="https://cdn.jsdelivr.net/gh/tk-jiguang/jiguang-ai-skills@main/docs/media/demo-en.mp4">MP4</a></sub></td>
<td align="center"><img src="docs/media/remake-cardigan.webp" width="250" alt="爆款复刻"><br><sub>照着左边的结构给开衫复刻 · <a href="https://cdn.jsdelivr.net/gh/tk-jiguang/jiguang-ai-skills@main/docs/media/remake-cardigan.mp4">MP4</a></sub></td>
</tr>
</table>

<sub>👆 输入只有一张（AI 模拟的）手机随手拍商品照。镜头由极光 AI 生成，配音、字幕、BGM 在本地自动剪成 15 秒 9:16 成片；右边是先拆解这条成片、再换成另一件商品复刻出来的视频。全部 AI 生成，商品为虚构，卖点仅作演示。整套演示 2026-11 实测约 4 积分（按现在 1 积分 = ¥1 换算），<a href="examples/demo-blender">可以照着复现</a>。</sub>

```bash
npx skills add tk-jiguang/jiguang-ai-skills
```

</div>

---

## 中文

把电商卖家天天要做的图和视频，拆成 **23 个能单独安装的 Agent Skill**：先教 Agent 怎么策划（找对标、拆爆款、写钩子、排镜头、定风格、定套图），再由 [极光 AI](https://vi.91jiguang.com) 真的把图和视频生成出来，最后在本地剪成片、按平台规则质检、导出各平台规格。

- 🎯 **找对标 → 拆爆款 → 复刻**：整理对标账号和爆款选题 → 极光拆解一条爆款的钩子、节奏、卖点证明、镜头表 → 换成你的商品重写镜头 → 直接出片。
- 🖼 **一张商品照出整套图**：白底主图、卖点 / 场景 / 细节 / 尺寸副图、模特上身、详情页 / A+、促销海报、节日换景，整套风格统一、商品不走样。
- 🎞 **图变视频、成片、直播**：图生视频镜头、UGC 风格带货短片、本地配音字幕剪辑、多语言版本、直播话术与贴片、录播切片。
- 📈 **投放与质检**：品牌视觉规范、竞品主图对标、广告素材裂变测试矩阵、上架前按平台规则机检 + 人工清单。
- 🧠 **不写死模型**：每次先查极光实时模型和价格，按需求挑；扣费前先报价，确认后才提交；报不出价的不提交。
- 🔁 **重跑不重复扣费**：幂等键按「模型 + 提示词 + 参数 + 素材内容」计算，命令超时、网络断开后原样重跑，也不会建出第二个任务。
- ⚖️ **合规意识**：广告法绝对化用语检查、只写用户确认过的卖点、AI 人物不冒充真实买家、复刻只迁移结构不抄原片。

## 🎞 效果展示

**一张商品照 → 整套 Listing 图**（[`jiguang-main-image-set`](skills/jiguang-main-image-set/SKILL.md) 等，[提示词](examples/demo-blender/2-listing-set.jobs.json)）

<img src="docs/media/showcase-listing-set.webp" width="860" alt="一张商品照生成整套主图">

**促销海报 · A+ 横幅**（[`jiguang-promo-poster`](skills/jiguang-promo-poster/SKILL.md)、[`jiguang-detail-page`](skills/jiguang-detail-page/SKILL.md)）

<img src="docs/media/06-poster.webp" height="300" alt="促销海报"> <img src="docs/media/08-aplus-banner.webp" height="300" alt="A+ 横幅">

**平铺图 → 模特上身**（[`jiguang-model-try-on`](skills/jiguang-model-try-on/SKILL.md)）

<img src="docs/media/showcase-try-on.webp" width="760" alt="平铺图生成模特上身">

**爆款拆解与换品复刻**（[`jiguang-viral-breakdown`](skills/jiguang-viral-breakdown/SKILL.md) → [`jiguang-viral-remake`](skills/jiguang-viral-remake/SKILL.md)）：拆解输出 [breakdown.md](examples/viral-remake-demo/breakdown.md)，改写镜头表 [clone-plan.md](examples/viral-remake-demo/clone-plan.md)，出片见上方右侧视频。

<details>
<summary>拆解结果节选</summary>

```text
## 可复用结构
痛点提问（真人出镜+字幕） → 极简操作演示（特写手部动作） → 参数卖点卡片（图文静态）
→ 场景化成品展示（户外/生活场景） → 促销卡片+行动号召（限时/季节主题+按钮）

## 复刻要点
- 开头必须用一句精准的痛点问句配合真人微笑出镜，3 秒内完成钩子，不要铺垫
- 操作演示段落只拍手部特写，动作不超过两步（放料+按键），强调「傻瓜式」易用感
- 参数卡片用图标+短句的静态图呈现，口播同步念出关键数字，形成视听双重记忆
```

</details>

## 📦 安装

```bash
npx skills add tk-jiguang/jiguang-ai-skills            # 一行安装（skills CLI）
```

Claude Code 里也可以用插件市场：

```text
/plugin marketplace add tk-jiguang/jiguang-ai-skills
/plugin install jiguang-ai-skills@jiguang-ai-skills
```

手动安装（每个 skill 文件夹自带所需脚本、许可证和署名，只复制需要的也行）：

```bash
git clone https://github.com/tk-jiguang/jiguang-ai-skills.git && cd jiguang-ai-skills
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/     # Claude Code（或项目内 .claude/skills/）
mkdir -p ~/.codex/skills  && cp -r skills/* ~/.codex/skills/      # Codex
mkdir -p .cursor/skills   && cp -r skills/* .cursor/skills/       # Cursor（项目内）
```

其他支持 `SKILL.md` 的 Agent，把 `skills/` 下的文件夹复制到它的 skills 目录即可。

## 🔑 配置 Key

1. 登录 [极光 AI 开发者中心](https://vi.91jiguang.com/developer)，创建 API Key（形如 `jg_live_...`）。
2. 在终端运行，粘贴 Key（输入不显示，保存在 `~/.config/jiguang/api_key`，权限 600）：

   ```bash
   python3 skills/jiguang-ai/scripts/jiguang.py set-key
   python3 skills/jiguang-ai/scripts/jiguang.py check      # 能列出模型数量就好了
   ```

   也可以设置环境变量 `JIGUANG_API_KEY`。
3. 已经在 Agent 里配置了极光 MCP（`https://vi.91jiguang.com/api/mcp`）的，也可以直接用 MCP 工具。

计费按积分：查模型、查任务、报价不扣积分；生成才扣，失败自动退回。实时价格见 [模型价格表](https://vi.91jiguang.com/model-pricing)，或运行 `jiguang.py models`。

## 🚀 对 Agent 这样说

```text
用 jiguang-benchmark-accounts 帮我分析这 5 个对标账号（截图在 ./benchmark），挑 10 个适合我保温杯的爆款选题
用 jiguang-viral-breakdown 拆这条爆款 ./viral.mp4，告诉我它为什么能爆
照着这条爆款给我的保温杯复刻一条 10 秒英文视频（jiguang-viral-remake），先给我看镜头表
用 jiguang-ugc-video-ad 给这款筋膜枪做 3 条 TikTok UGC 风格开箱视频，先报总价
用 jiguang-main-image-set 按 ./cup.jpg 做一套 TikTok Shop 主图：1 张白底 + 5 张副图
用 jiguang-competitor-main-image 看看这 6 张竞品主图（./competitors），给我做差异化主图
用 jiguang-ad-creative-test 给这个商品出 3 个钩子 × 2 种画面的广告图测试矩阵
上架前用 jiguang-listing-qa 按 TikTok Shop 规则检查 ./out 里的图
```

## 🧭 流水线

```text
对标账号 ─► jiguang-benchmark-accounts ─► 爆款视频 ─► jiguang-viral-breakdown ─► jiguang-viral-remake ─┐
                                                                                                       │
品牌 ─► jiguang-brand-visual-system ─┐                                                                 │
竞品主图 ─► jiguang-competitor-main-image ─┤                                                            │
                                     ▼                                                                 │
商品照 ─► jiguang-white-bg-main-image ─► jiguang-main-image-set ─► jiguang-listing-qa（上架前质检）       │
   │       jiguang-lifestyle-scene · jiguang-model-try-on · jiguang-detail-page                       │
   │       jiguang-promo-poster · jiguang-batch-image-edit · jiguang-ad-creative-test（素材裂变）       │
   │                                                                                                   ▼
   └─► jiguang-hook-3s-script ─► jiguang-selling-point-storyboard ─► jiguang-video-prompt-craft ─► 极光出片
          jiguang-image-to-video · jiguang-ugc-video-ad ─────────────────────────────────────────────┤
                                                                                                   ▼
                     jiguang-video-assemble（配音 + 字幕 + BGM）─► jiguang-platform-export（规格 + 封面）
                     jiguang-live-commerce（直播话术 · 贴片 · 录播切片）
```

---

## 🧩 Skill 列表

**入口**

| Skill | 做什么 | 扣费 |
|---|---|---|
| [`jiguang-ai`](skills/jiguang-ai/SKILL.md) | 配置 Key、查模型和价格、报价、出图、图生视频、批量、放进极光画布。其他 skill 都用它的调用方式 | 按所选模型 |

**视频（11 个）**

| Skill | 做什么 | 扣费 |
|---|---|---|
| [`jiguang-benchmark-accounts`](skills/jiguang-benchmark-accounts/SKILL.md) | **对标账号与爆款选题**：整理对标账号、爆款选题库与打分、评论洞察、和自己的差距，给出下一条视频方案 | 免费（拆原片按条计费） |
| [`jiguang-viral-breakdown`](skills/jiguang-viral-breakdown/SKILL.md) | **爆款拆解**：本地 MP4 → 钩子、5 段节奏、卖点证明、镜头级拉片、可复用 / 不可复用清单（[示例](examples/viral-remake-demo/breakdown.md)） | 拆解按条计费 |
| [`jiguang-viral-remake`](skills/jiguang-viral-remake/SKILL.md) | **爆款复刻出片**：照着拆解给你的商品重写镜头表（保守 / 平衡 / 大胆，或只换商品和人），确认后出片（[示例](examples/viral-remake-demo/clone-plan.md)） | 改写免费，出片按模型 |
| [`jiguang-hook-3s-script`](skills/jiguang-hook-3s-script/SKILL.md) | **3 秒钩子**：100 条中文带货钩子公式，一次出 6–10 版开场（台词 + 画面 + 花字），广告法自检 | 免费（出首帧图按模型） |
| [`jiguang-video-prompt-craft`](skills/jiguang-video-prompt-craft/SKILL.md) | **视频提示词写法**：多镜头时间轴、参考图分工、运镜词表、商品一致性锁，带货 / 热梗 / 门店引流模板 | 免费（出片按模型） |
| [`jiguang-selling-point-storyboard`](skills/jiguang-selling-point-storyboard/SKILL.md) | **卖点分镜表**：15 / 30 / 60 秒结构，输出 storyboard.json 和每个镜头的出图 / 出视频提示词 | 免费（补素材按模型） |
| [`jiguang-image-to-video`](skills/jiguang-image-to-video/SKILL.md) | **主图转视频**：商品图 → 图生视频镜头，商品一致性锁，开箱 / 试穿 / 演示 / 对比镜头模板 | 按模型 |
| [`jiguang-ugc-video-ad`](skills/jiguang-ugc-video-ad/SKILL.md) | **UGC 风格带货视频**：人设 → AI 达人首帧 → 口播 / 开箱 / 上手镜头 → 成片 → 打分自检，AI 人物按平台要求标注 | 按模型 |
| [`jiguang-video-assemble`](skills/jiguang-video-assemble/SKILL.md) | **本地成片**：极光片段 + 图片 → 配音、字幕花字、转场、BGM、响度标准化，多语言版本 | 免费（本地 ffmpeg） |
| [`jiguang-live-commerce`](skills/jiguang-live-commerce/SKILL.md) | **直播带货**：带合规自查的直播话术脚本、直播间贴片 / 背景图、录播高光切片 | 贴片按模型，切片免费 |
| [`jiguang-platform-export`](skills/jiguang-platform-export/SKILL.md) | **平台导出与封面**：TikTok Shop / 抖音 / 视频号 / 小红书 / 亚马逊规格，封面标题 A/B | 免费 |

**图片（11 个）**

| Skill | 做什么 | 示例 | 扣费 |
|---|---|---|---|
| [`jiguang-brand-visual-system`](skills/jiguang-brand-visual-system/SKILL.md) | **品牌视觉规范**：色板、字体气质、光线、构图、文案语气、禁用项，输出 brand.json 给其他 skill 复用 | | 免费（样张按模型） |
| [`jiguang-competitor-main-image`](skills/jiguang-competitor-main-image/SKILL.md) | **竞品主图对标**：逐张拆竞品主图结构 → 共性与空白 → 差异化主图策略 → 生成 | | 按模型 |
| [`jiguang-white-bg-main-image`](skills/jiguang-white-bg-main-image/SKILL.md) | **白底主图**：亚马逊 / TikTok Shop 等主图规则写进提示词，出图后自动检查白底、占比、尺寸 | <img src="docs/media/01-white-main.webp" width="80"> | 按模型 |
| [`jiguang-main-image-set`](skills/jiguang-main-image-set/SKILL.md) | **主图套图**：1 张白底首图 + 4–8 张副图，先定风格和文案再批量出，整套统一 | <img src="docs/media/03-benefits.webp" width="80"> | 按模型 × 张数 |
| [`jiguang-lifestyle-scene`](skills/jiguang-lifestyle-scene/SKILL.md) | **场景图**：按品类给场景，平铺、微距、氛围、居家户外，商品不变形 | <img src="docs/media/02-scene.webp" width="80"> | 按模型 |
| [`jiguang-model-try-on`](skills/jiguang-model-try-on/SKILL.md) | **模特上身与多角度**：同一模特同一件衣服多角度一致，拼九宫格 | <img src="docs/media/09-model-front.webp" width="60"> | 按模型 |
| [`jiguang-detail-page`](skills/jiguang-detail-page/SKILL.md) | **详情页 / A+**：卖点信息图、尺寸图、对比图、模块化 A+，拼长图或切模块 | <img src="docs/media/05-size.webp" width="80"> | 按模型 |
| [`jiguang-promo-poster`](skills/jiguang-promo-poster/SKILL.md) | **促销海报与广告图**：大促 banner、TikTok / Meta 广告图、社媒封面，违禁词检查 | <img src="docs/media/06-poster.webp" width="60"> | 按模型 |
| [`jiguang-batch-image-edit`](skills/jiguang-batch-image-edit/SKILL.md) | **批量改图**：一批商品图换背景、换色、节日化、图中文字翻译成目标市场语言 | <img src="docs/media/07-holiday-edit.webp" width="80"> | 按模型 × 张数 |
| [`jiguang-ad-creative-test`](skills/jiguang-ad-creative-test/SKILL.md) | **投放素材裂变与 A/B 测试**：钩子 × 画面 × 卖点 × CTA 测试矩阵，批量出图、命名规则、测试记录表 | | 按模型 × 张数 |
| [`jiguang-listing-qa`](skills/jiguang-listing-qa/SKILL.md) | **上架前质检**：脚本按平台规则机检尺寸、比例、体积、白底、占比，再按清单人工查错字、违禁词、假认证、AI 标注 | | 机检免费（重出图按模型） |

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
python3 scripts/audit_images.py out/ --platform tiktok-shop          # 上架前机检（需 pillow）
```

本地成片、导出、切片、白底检测、机检、拼图脚本需要 `pip install -r requirements.txt` 和 ffmpeg（含 libass）。

## 🧪 测试

```bash
python3 tools/sync_scripts.py --check
python3 -m unittest discover -s tests -v      # 全部打本地模拟接口，不访问真实服务、不扣费
```

## 🔗 相关

- [极光 AI](https://vi.91jiguang.com)：TikTok 卖家的 AI 图片 / 视频创作工作台，网页里也能用同样的模型
- [网站上的 Skill](https://vi.91jiguang.com/inspiration/skills)：14 个能在网页里直接做、也能发给 Agent 的玩法，每个都有步骤、资料和真实成片
- [电商提示词库](https://vi.91jiguang.com/prompts)：四百多条商品图和带货视频提示词，按版式、拍法、节日分好类，不用登录就能复制
- [模型目录](https://vi.91jiguang.com/models)：每个模型一页，看实时价格、时长和分辨率、近 7 天成功率、调用示例
- [ai-media-mcp](https://github.com/tk-jiguang/ai-media-mcp)：极光 AI 的远程 MCP 服务和 REST API 接入说明
- [Agent 接入指南](https://vi.91jiguang.com/api/v1/agent-guide.md)：给 Agent 读的最新接口说明

## 📜 致谢与许可

本仓库以 MIT 许可发布，© 2026 TK极光。

方法和结构参考、改编自以下 MIT 许可的开源项目，部分本地处理脚本原样收录，逐项说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)：

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)、[xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)：仓库形态、视频流水线、电商出图 skill，本地成片 / 切片 / 白底检测 / 拼图脚本
- [motiful/product-shots](https://github.com/motiful/product-shots)：主图硬规则、A+ 模块、多角度身份锚点、广告图规则
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)：电商场景模板、整套风格锁、平台预检
- [sharon-laicc/viral-video-decomposer](https://github.com/sharon-laicc/viral-video-decomposer)、[hongfamonvAI/hook-lab](https://github.com/hongfamonvAI/hook-lab)、[rediumvex/viral-hooks-skill](https://github.com/rediumvex/viral-hooks-skill)：拉片拆解与钩子公式
- [wangcanyu/daihuo-fanpai](https://github.com/wangcanyu/daihuo-fanpai)：带货复刻的模式划分
- [JuneYaooo/social-account-doctor](https://github.com/JuneYaooo/social-account-doctor)、[jiazhangan44-web/duibiao-chaijie-zhushou](https://github.com/jiazhangan44-web/duibiao-chaijie-zhushou)、[m11dh/self-media-workflow-skill](https://github.com/m11dh/self-media-workflow-skill)：找对标、拆爆款、选题评分、差距分析
- [TheMattBerman/scrollclaw](https://github.com/TheMattBerman/scrollclaw)、[HiAPIAI/awesome-ai-video-workflows](https://github.com/HiAPIAI/awesome-ai-video-workflows)、[rediumvex/ai-video-generator-claude](https://github.com/rediumvex/ai-video-generator-claude)、[11Yuxuanyang/seedance-viral-forge](https://github.com/11Yuxuanyang/seedance-viral-forge)：UGC 视频流程与视频提示词结构
- [yhhgongzuo/Main-Image-Design](https://github.com/yhhgongzuo/Main-Image-Design)、[elangan1997-cmyk/ecommerce-main-image-skill](https://github.com/elangan1997-cmyk/ecommerce-main-image-skill)、[along-ai-tech/ecommerce-design-skill-pack](https://github.com/along-ai-tech/ecommerce-design-skill-pack)：主图策划、竞品拆解、视觉风格系统、直播话术与贴片
- [forest-USTC/ecommerce-visual-planning-skill](https://github.com/forest-USTC/ecommerce-visual-planning-skill)、[Gayaya999/ecommerce-detail-page-generator](https://github.com/Gayaya999/ecommerce-detail-page-generator)、[dlazy-ai/ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills)、[AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads)：合规规则库、平台规格、品牌规范、投放素材测试

平台规则经常变化，上传前以各平台官方说明为准。商品图和视频中的卖点、数据须真实可证明；示例中的商品为虚构，画面均为 AI 生成。
