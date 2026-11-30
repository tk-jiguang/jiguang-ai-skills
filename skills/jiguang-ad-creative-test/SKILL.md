---
name: jiguang-ad-creative-test
description: "投放素材裂变与 A/B 测试：把一个商品拆成「钩子 × 画面 × 卖点 × 行动号召」测试矩阵，按一轮只测一个变量排好测试计划，统一命名后用极光 AI 批量出广告图变体（短视频变体交给视频类 skill），配一张测试记录表；用户从 TikTok / Meta 等广告后台导出数据后，按事先定好的指标和样本量判定赢家、决定下一轮。Use when the user says 素材裂变, 广告素材, 投放素材, 素材测试, A/B 测试, AB test, 多版本, 出几版广告图, 测哪个好, 素材疲劳, 换素材, 赢家素材, TikTok 广告图, Meta 广告图, ad creative variants, creative testing, split test, ad variations, test hooks, which ad performs better."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 投放素材裂变与 A/B 测试 · Ad Creative Test

投广告最怕「一次出十张都不一样，跑完也不知道是哪一点起了作用」。这个 skill 先把素材拆成四个变量——**钩子、画面、卖点、行动号召**——每轮只动一个，其余锁死；用极光 AI 批量出变体，统一命名、记进测试表；数据回来后按事先定好的规则判输赢，再进下一轮。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-ad-creative-test/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-ad-creative-test 给这个保温杯做第一轮 TikTok 广告图测试，测 4 个钩子，先报价
这是上周广告后台导出的 CSV，帮我看哪版赢了，下一轮测什么
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品图 | 是 | 白底或实拍图，作为每个变体的参考图 |
| 真实卖点 | 是 | 每条附依据；没依据的不进素材 |
| 投放平台与版位 | 是 | TikTok 信息流、Meta 信息流 / Stories 等；比例、安全区、文字限制以投放后台当前版位规格为准 |
| 测试目标 | 是 | 要优化的主指标：点击率、加购率、转化率、获客成本、ROAS 之一 |
| 预算与每轮变体数 | 是 | 决定一轮测几个变体；预算少就少测几个 |
| 品牌规范 | 可选 | `brand/brand.json`（见 `jiguang-brand-visual-system`）；没有就先定一段风格锁 |
| 历史数据 | 可选 | 广告后台导出的 CSV，用来定上一轮赢家和基线 |

## 步骤

1. **定这一轮要回答的问题**：写成一句假设，例如「痛点提问式钩子比结果先行式点击率高」。写清主指标、护栏指标（如花费、退款率）、受众、版位、每个变体要攒多少数据才判定、什么时候停。**这些都在上线前定好，跑的过程中不改。**
2. **排矩阵**：四个变量的选项见 [references/test-matrix.md](references/test-matrix.md)。默认三轮：
   - 第 1 轮测**钩子**（3–4 个），画面、卖点、行动号召锁死
   - 第 2 轮用赢的钩子测**画面**（白底 / 场景 / 上手 / 对比 / 细节）
   - 第 3 轮测**卖点表述或行动号召**

   只换尺寸、只换颜色不算新创意，不单独占测试名额。
3. **写变体**：每个变体一行，按命名规则起名（[references/naming-and-log.md](references/naming-and-log.md)），例如 `cup-r1-hookpain-scene-keepcold-shop-v1`。所有变体的**商品描述段和风格锁逐字相同**，只改被测的那一段，保证商品不走样、差异只来自被测变量。
4. **报价出图**（扣费，先预览）：

   ```bash
   python3 scripts/jiguang.py models --type image
   python3 scripts/jiguang.py batch r1-jobs.json                                    # 预览张数和总价
   python3 scripts/jiguang.py batch r1-jobs.json --yes --wait --download out/r1/     # 用户确认后
   python3 scripts/make_grid.py out/r1/* --cols 4 --cell 600 --out out/r1-contact-sheet.jpg   # 拼一张对比图给用户看（需 pip install pillow）
   ```

   - 比例按版位填（例如 9:16、1:1、4:5），模型不支持的比例换模型，不要硬裁。
   - 图上文字尽量后期加；让模型写字时把原文放进英文双引号，并写 `Spell all text exactly as given; no other text.`
   - 短视频变体：钩子交给 `jiguang-hook-3s-script`，镜头交给 `jiguang-image-to-video` 或 `jiguang-viral-remake`，**用同一套命名**记进同一张测试表。
5. **上线前质检**：交给 `jiguang-listing-qa`（广告图也要过广告法、平台政策、AI 内容标注）。
6. **建测试记录表**：`creative-tests.csv`，每个变体一行，表头见 [references/naming-and-log.md](references/naming-and-log.md)。生成的文件名、任务号从 `out/r1/manifest.json` 回填。
7. **读数据**（用户从广告后台导出 CSV 给你）：
   - 先核对每个变体的投放是否正常（预算、受众、版位一致，没有中途改动），数据是否完整
   - 只用事先定好的主指标判定；样本没攒够就写「数据不足，继续跑」，**不要中途看到好看就停**
   - 差异小于事先定的最小差异，结论是「没有明显差别」，不要硬选赢家
   - 结论只适用于这次测的受众和版位，不要推广到别处
8. **决定下一轮**：赢家进入下一轮的对照组，换下一个变量。素材是否疲劳只看时间序列（同一素材点击率、转化率持续下滑），不按「上线几天」一刀切。

## 红线

- 不编造用户评价、买家秀、达人推荐、销量、「已售 10 万」、倒计时等虚假紧迫感。
- 不做没依据的前后对比；AI 生成的人物要按平台要求标注，不冒充真实用户或代言人。
- 价格、折扣、活动时间只用用户确认的，不确定就不上图。
- 不承诺「点击率提升 X%」，所有预期写「需测试验证」。

## 检查清单

- [ ] 这一轮只动一个变量；假设、主指标、判定样本、停止条件在上线前写好
- [ ] 变体的商品描述段和风格锁逐字相同
- [ ] 命名统一，测试表每行能对上文件和任务号
- [ ] 出图前报了张数和总价；没选【动图】模型；比例符合版位
- [ ] 素材过了 `jiguang-listing-qa`
- [ ] 判定时核对了投放是否一致、样本是否够；没有提前停、没有硬选赢家

## 常见问题

| 问题 | 处理 |
| --- | --- |
| 预算只够测 2 个 | 就测 2 个：对照组 + 一个最有把握的新钩子 |
| 变体之间商品长得不一样 | 商品描述段逐字一致；换清晰白底图当参考；只改被测那一段 |
| 两版数据差不多 | 结论写「无明显差别」，留下成本低的那版，下一轮换变量 |
| 用户想一次测 4 个变量 | 解释交叉混在一起分不出原因；真要多变量就按组合设计、样本量会大很多，先跟用户算预算 |
| 赢家跑了几周点击率下滑 | 用同一钩子换画面做新一轮，而不是整个推翻 |
| 后台导出的列名不一样 | 先列出映射关系让用户确认，再算指标 |

## 致谢

本 skill 的方法参考并改编自以下 MIT 许可的开源项目，出图改为调用极光 AI：

- [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads)（MIT，Copyright (c) 2026 Daniel Agrici (AgriciDaniel)）：素材盘点与「只改尺寸不算新创意」、疲劳只看时间序列（`skills/ads-creative`）；实验预先声明假设、主指标、护栏、停止规则，不偷看提前停、不把噪声当赢家（`skills/ads-test`）；TikTok 素材规格以官方当前版位为准、不编造 UGC 和证言（`skills/ads-tiktok`、`ads/references/tiktok-creative-specs.md`）；生成与拍摄变体的商品保真和人工审核要求（`skills/ads-generate`、`skills/ads-photoshoot`）；文案框架与风险检查（`ads/references/copy-frameworks.md`）
- [dlazy-ai/ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills)（MIT，Copyright (c) 2026 dlazy）：一张商品图裂变成套、「商品保真段逐字相同、只换镜位段」的写法（`skills/fission-pattern`、`docs/pipelines.md`）
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`make_grid.py` 拼图脚本（原样收录）
