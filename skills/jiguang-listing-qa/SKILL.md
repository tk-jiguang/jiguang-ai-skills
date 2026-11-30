---
name: jiguang-listing-qa
description: "上架前质检：一批商品图（主图、副图、详情页、广告图）上架或投放前，先用脚本机检尺寸、比例、体积、格式、透明底、主图白底与商品占比，再按清单逐张人工审文字错字、广告法用语、数据背书、画面暗示的宣称、AI 图冒充实拍、假认证、他人品牌、商品和实物是否一致，按亚马逊 / TikTok Shop / Temu / Shopee / 淘宝规则给出不合格项、P0/P1/P2 修改清单，必要时用极光 AI 重出不合格的那几张。Use when the user says 质检, 上架前检查, 投前质检, 合规检查, 图片审核, 主图诊断, 详情页诊断, 帮我看看主图, 主图合不合规, 会不会被驳回, 平台规则, 广告法, 违禁词, listing QA, image compliance check, pre-launch check, audit my product images, Amazon image requirements, TikTok Shop image policy."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 上架前质检 · Listing QA

图做完不等于能上架。这个 skill 在上架或投广告前把一批图过两遍：**脚本机检**查得出来的硬指标（尺寸、比例、白底、占比、体积），**人工逐张看**机器查不出来的风险（错字、违规用语、画面暗示的功效、AI 图冒充实拍、假认证、他人品牌、和实物不一致），最后给一份按优先级排好的修改清单。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-listing-qa/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-listing-qa 检查 ./out 里这套 TikTok Shop 主图，能不能直接上架
这 7 张亚马逊图帮我质检一下，第一张是主图，有问题的给我改法
投 TikTok 广告前看看这批广告图有没有违规风险
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 图片 | 是 | 一个文件夹或若干文件；主图是哪张（默认按文件名排序第一张） |
| 平台 | 是 | 亚马逊 / TikTok Shop / Temu / Shopee / 淘宝天猫 / 抖音 / 独立站……没说就问，不要猜 |
| 用途 | 是 | 商品主图位 / 详情页 / A+ / 广告投放 / 社媒，规则不同 |
| 品类 | 建议 | 食品、保健、化妆品、母婴、数码、潮玩等有专项红线 |
| 卖点依据 | 建议 | 图上每个数字和功效背后的证据（检测报告、证书、实测条件）；没有就按「无背书」处理 |
| 实物照片 | 建议 | 用来核对 AI 图里的商品和实物是否一致 |

## 步骤

1. **确认平台和用途**。同一批图发多个平台时，分别检查，不要拿最松的标准。
2. **机检**（不扣费，只依赖 Pillow）：

   ```bash
   python3 scripts/audit_images.py out/ --platform tiktok-shop --main 01-main.jpg
   python3 scripts/audit_images.py out/ --platform amazon --json > qa-machine.json
   ```

   - 输出每张的尺寸、比例、体积、格式、是否带透明通道；主图另算边缘白色占比、背景色、商品长边占比、包围盒面积占比。
   - ✗ 是来源里的官方硬规则，⚠ 是运营经验值或建议；每条后面写了来源。退出码 1 表示有 ✗，2 表示用法或输入有问题。
   - `--platform` 只用来检查**商品图组**（主图 + 副图的轮播图位）；详情页长图、广告图、海报另外跑，不加 `--platform`（用 `--check-white` 或不加参数看基础信息），否则会被误报「不是正方形」。
   - 白底不纯或占比不够，可以先试 `python3 scripts/check_main_image.py 主图.jpg --fix 修正后.jpg`（需 `pip install pillow numpy`；只压白底、调占比，不改商品），改完再机检一次。
3. **人工逐张看**：按 [references/compliance-checklist.md](references/compliance-checklist.md) 的清单逐张过，**画面和文字同等审查**——把每张图的画面翻译成一句陈述句（例如「这个杯子从早上到傍晚都还冒热气」），用审文案的标准审这句话。必查：
   - 文字：错字、乱码、语言对不对、手机上缩到缩略图还看不看得清
   - 用语：绝对化用语、没有背书的数字、医疗化暗示、贬低具名竞品
   - 画面：前后对比、时间对比等暗示功效的画面有没有测试依据
   - 真实性：AI 图 / 渲染图有没有承载工艺、材质、色彩还原这类必须实拍的卖点；平台是否禁止渲染图（TikTok Shop、亚马逊主图）
   - 背书：认证标志、检测报告样式、评分星级、销量、「买家秀」有没有真实来源
   - 他人权利：别人的品牌、Logo、IP 形象、明星或可识别真人
   - AI 标注：AI 生成的人物、场景是否按平台和目标市场要求标注（如 TikTok 的 AIGC 标注、中国大陆《人工智能生成合成内容标识办法》）；写实 AI 人物有没有讲「我用了」这类亲身经历
   - 一致性：商品颜色、Logo、配件、规格和实物 / 首图是否一致；有没有展示不随货的东西
4. **五维自审**（套图、详情页才做）：合规性、利益翻译度、视觉第一落点、触感 / 媒介表达、叙事连贯性，每维 0–100 单独打分，**任一维低于 80 就只改那一维再重打**，不能用别的维度高分抵消。**每条扣分都要指到具体位置**（「图 3 主标题第 2 行」），只给分数不给位置视为没做。评分口径见 [references/compliance-checklist.md](references/compliance-checklist.md) 末尾。
5. **出报告**（格式见下），不合格项按 P0 / P1 / P2 排序。
6. **修**：用户同意后再动手。文字类问题能后期改就后期改；需要重出的图，用原来的提示词改掉问题点，先预览报价，确认后再出：

   ```bash
   python3 scripts/jiguang.py models --type image
   python3 scripts/jiguang.py generate --model <图片模型id> --prompt-file prompts/03-fixed.txt \
     --image ./photos/front.jpg --param aspect_ratio=1:1           # 预览，不扣费
   python3 scripts/jiguang.py generate --model <图片模型id> --prompt-file prompts/03-fixed.txt \
     --image ./photos/front.jpg --param aspect_ratio=1:1 --yes --wait --download out/fixed/
   ```

   同一提示词要出新的一版才加 `--variant 2`；改了提示词本身就是新任务，不用加。改完对修过的图**重新机检 + 人工复核**。

## 报告格式

```markdown
## 质检结论：{可以上架 / 改完再上 / 不建议上}（平台：{TikTok Shop}，{7} 张）

### P0 立即修（不修会被驳回或有法律风险）
| 文件 | 位置 | 问题 | 风险类型 | 依据 | 改法 |
| --- | --- | --- | --- | --- | --- |
| 03-benefit.jpg | 主标题 | 「全网最保冷」 | 绝对化用语 | 广告法第九条【法】 | 改为「冰块放一夜还在」并附实测条件，或删除 |

### P1 本次一起改（明显影响转化或审核）
### P2 下次迭代
### 机检结果摘要（附 audit_images.py 输出）
### 需要用户确认 / 补资料
- 图 5「通过 FDA 认证」有没有证书编号？没有就删
```

- 依据要写清来源等级：【法】法律法规明文、【推】由法条推导的做法、【验】需要在卖家后台核实的平台细则。**查不到官方依据就直说查不到**，不要拿设计工具博客、代运营文章充当依据。
- 结论只是结构化自查，**不构成法律意见**；高风险品类上线前仍要走平台预审和资质核对。

## 平台要点（详见 [references/platform-rules.md](references/platform-rules.md)）

| 平台 | 最容易被驳回的 |
| --- | --- |
| 亚马逊 | 主图不是纯白、商品占比不到 85%、主图加了文字 / Logo / 水印；主图必须是真实商品照片 |
| TikTok Shop | 非正方形、小于 600×600、主图不是纯白正面实拍、主图加了文字 / Logo / 边框；**不允许商品的数字渲染图** |
| Temu | 公开规则不完整，比例、文字、AI 图、数量都要到卖家中心确认；同款多链接主图要有差异 |
| Shopee / 淘宝 | 各站点、类目差异大，以卖家后台为准 |
| 抖音电商 | 第一张主图要求是真实商品图 |

**用 AI 出的商品图上架有平台风险**：TikTok Shop 明确不允许数字渲染图，亚马逊主图要求真实照片。主图位优先用实拍图做「去背景、修白底、调占比」的编辑；AI 图更适合场景、氛围、广告素材，并且不要用它承载工艺、材质、色彩还原这类卖点。

## 检查清单

- [ ] 平台和用途已确认；每个平台分别检查
- [ ] 机检跑过，✗ 项全部处理或说明原因
- [ ] 每张图都过了人工清单，画面也翻译成陈述句审过
- [ ] 所有数字、功效、认证、评分都有真实依据，或已删除
- [ ] AI 图没有承载必须实拍的卖点；平台禁止渲染图的位置没有放 AI 图
- [ ] 报告里每条问题都写了位置、风险类型、依据和改法
- [ ] 重出的图已重新机检和复核；扣费前报过价

## 常见问题

| 问题 | 处理 |
| --- | --- |
| 机检说白底只有 9x% | 多半是浅灰棚拍墙或阴影；用 `check_main_image.py --fix` 压白，或重出时写明「纯白 #FFFFFF 背景，无阴影」 |
| 占比不够 85% | 裁切放大商品，或重出时写明「商品占画面约 85–90%」 |
| 透明 PNG | 压平成白底 JPEG 再传（亚马逊可能把透明转成黑色） |
| 用户坚持要「最强」「第一」 | 加强视觉冲击可以，红线不能碰；说明是哪条规则 |
| 平台规则查不到原文 | 标【验】，写「以卖家后台最新规则为准」，不要编 |
| 数字有检测报告 | 图上或详情页写明检测机构、报告编号、测试条件；只写报告里有的结论 |
| 机检全过就算合格？ | 不算。文字、Logo、认证、商品一致性只能人工看 |

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，机检脚本 `audit_images.py` 为本仓库自写：

- [forest-USTC/ecommerce-visual-planning-skill](https://github.com/forest-USTC/ecommerce-visual-planning-skill)（MIT，Copyright (c) 2026 ecommerce-visual-planning contributors）：分层合规规则库、画面构成的宣称、AI 图不能承载工艺宣称、引用来源分级、五维独立自审（`references/compliance-rules.md`、`SKILL.md`）
- [Gayaya999/ecommerce-detail-page-generator](https://github.com/Gayaya999/ecommerce-detail-page-generator)（MIT，Copyright (c) 2026 Better call Even）：按平台的图片与 AI 图政策、证据等级（`references/platform-profiles.json`、`SKILL.md`）
- [along-ai-tech/ecommerce-design-skill-pack](https://github.com/along-ai-tech/ecommerce-design-skill-pack)（MIT，Copyright (c) 2026 wuzhilong0811）：主图 / 详情页诊断维度与 P0/P1/P2 行动清单、「先诊断再开方」的替换位置标注（`skills/01_品牌与视觉定位/竞品详情页视觉拆解`、`skills/06_质检与交付/详情页转化医生·先诊断再开方`、`skills/06_质检与交付/图片处理专家`）
- [dlazy-ai/ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills)（MIT，Copyright (c) 2026 dlazy）：可机检规则的字段口径与各平台经验值（`shared/references/platform-specs.md`）、上架前逐张质检的流程位置（`docs/pipelines.md`）
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`check_main_image.py` 白底检测与修正脚本（原样收录）
- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT，Copyright (c) 2026 motiful）：亚马逊主图规格的整理（`audit_images.py` 规则数值的来源之一）
