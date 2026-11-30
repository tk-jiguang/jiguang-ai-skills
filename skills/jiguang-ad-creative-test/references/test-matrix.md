# 测试矩阵

## 四个变量

| 变量 | 代号 | 选项（挑 3–4 个进一轮） | 说明 |
| --- | --- | --- | --- |
| 钩子 Hook | `hook*` | `hookpain` 痛点提问 · `hookresult` 结果先行 · `hookcontrast` 反差对比 · `hookscene` 场景代入 · `hooknumber` 具体数字 · `hookquestion` 好奇提问 | 图上第一行字或视频前 3 秒；更多写法见 `jiguang-hook-3s-script` |
| 画面 Visual | 场景名 | `white` 白底 · `scene` 使用场景 · `hand` 手持上手 · `compare` 对比 · `detail` 细节特写 · `flatlay` 平铺 · `unbox` 开箱 | 每种画面只表达一件事 |
| 卖点 Benefit | 卖点简称 | 每个卖点一种表述，如 `keepcold`、`leakproof`、`bigsize` | 只用有依据的卖点；同一卖点换说法也算一个测试项 |
| 行动号召 CTA | `shop` / `learn` / `deal` | 立即购买 · 了解更多 · 限时优惠（真实活动才用） | 按钮文案以投放后台可选项为准 |

## 文案框架（挑一个当骨架，也可以不用）

| 框架 | 结构 | 风险检查 |
| --- | --- | --- |
| AIDA | 注意 → 兴趣 → 欲望 → 行动 | 别用耸动标题、暗示保证、隐藏条件 |
| PAS | 问题 → 放大 → 解决 | 痛点要有依据，不制造焦虑、不涉及敏感个人特征 |
| BAB | 之前 → 之后 → 桥梁 | 不做不现实的变化、不编时间线、不修改实拍证据 |
| 4P | 承诺 → 画面 → 证明 → 推动 | 每个承诺和证明都要有来源；不用虚构客户 |
| FAB | 特性 → 优势 → 利益 | 特性要真实，比较要有依据 |
| 故事型 | 人物 → 故事 → 解决 | 人物必须真实且授权；AI 人物不讲「我用了」的亲身经历 |

## 三轮计划（默认）

```text
第 1 轮  钩子：hookpain / hookresult / hookcontrast / hookscene
         画面 scene、卖点 keepcold、CTA shop 全部锁死
第 2 轮  画面：用第 1 轮赢的钩子，测 scene / hand / compare / detail
第 3 轮  卖点或 CTA：用前两轮的赢家，测 keepcold / leakproof / bigsize
```

每轮留一个上一轮的赢家当对照组。预算少时每轮 2–3 个变体也可以，宁可少测，不要一次改多个变量。

## 同一商品出变体的提示词写法

```text
[CAMPAIGN LOCK ... 风格锁，逐字相同 ...]
[PRODUCT] 参考图中的保温杯，严格保持形状、颜色、Logo、材质与参考图完全一致。   ← 所有变体逐字相同
[VARIABLE] 场景：清晨办公桌，杯子旁有一杯冰块，手从右侧入画拿起杯子。             ← 只改这一段
[LAYOUT] 画面 9:16，商品在下方 1/2，上方 30% 留给标题文字，不生成文字。
```

## 样本与判定（由用户和投放负责人定，写进测试计划）

- 主指标只选一个；护栏指标 1–2 个
- 每个变体判定前要攒到的展示 / 点击 / 转化数，按用户自己的历史数据和预算估算，写清楚是估算
- 最小有意义差异（例如点击率相对提升多少才算赢）
- 停止规则：到时间或到样本才看结果，中途不因为某版暂时领先就停

## 来源

- [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads)（MIT，Copyright (c) 2026 Daniel Agrici (AgriciDaniel)）：`ads/references/copy-frameworks.md` 文案框架与风险检查、`skills/ads-test` 实验设计
- [dlazy-ai/ecommerce-skills](https://github.com/dlazy-ai/ecommerce-skills)（MIT，Copyright (c) 2026 dlazy）：`skills/fission-pattern` 商品保真段不变、只换镜位段
