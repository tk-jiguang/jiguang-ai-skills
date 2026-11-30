# 命名规则与测试记录表

## 命名

```text
{商品}-{轮次}-{钩子}-{画面}-{卖点}-{CTA}-v{版本}
cup-r1-hookpain-scene-keepcold-shop-v1
cup-r1-hookresult-scene-keepcold-shop-v1
```

- 全小写、短横线分隔、不含空格和中文，方便在广告后台里搜索和筛选
- 同一个变体换尺寸：加后缀 `-916`、`-11`、`-45`，不算新变体
- 文件名、jobs.json 的 `name`、广告后台里的素材名用同一个名字

## jobs.json 示例

```json
[
  {"name": "cup-r1-hookpain-scene-keepcold-shop-v1", "model": "<图片模型id>",
   "images": ["./photos/front.jpg"], "params": {"aspect_ratio": "9:16"},
   "prompt_file": "prompts/r1-hookpain.txt"},
  {"name": "cup-r1-hookresult-scene-keepcold-shop-v1", "model": "<图片模型id>",
   "images": ["./photos/front.jpg"], "params": {"aspect_ratio": "9:16"},
   "prompt_file": "prompts/r1-hookresult.txt"}
]
```

提示词文件里风格锁和商品段逐字相同，只有 `[VARIABLE]` 段不同。路径相对 jobs.json 所在目录。

## 测试记录表 creative-tests.csv

```csv
creative_id,round,hypothesis,variable,hook,visual,benefit,cta,platform,placement,ratio,file,gen_id,launch_date,end_date,spend,impressions,clicks,ctr,add_to_cart,orders,cvr,cpa,roas,decision,notes
cup-r1-hookpain-scene-keepcold-shop-v1,1,痛点提问点击率更高,hook,hookpain,scene,keepcold,shop,tiktok,in-feed,9:16,out/r1/cup-r1-hookpain-scene-keepcold-shop-v1.jpg,gen_xxx,,,,,,,,,,,,pending,
```

- `file`、`gen_id` 从 `out/r1/manifest.json` 回填
- 数据列由用户从广告后台导出后填入；列名不一致时先列映射让用户确认
- `decision`：`pending` / `winner` / `no-difference` / `need-more-data` / `stop`

## 读数报告模板

```markdown
## 第 1 轮结论（{日期范围}，{平台 / 版位}）
- 假设：…
- 主指标：点击率；判定前每版至少 {N} 次点击（事先约定）
- 数据完整性：各版预算、受众、版位一致 ✓ / 中途有改动 ✗（说明）
| 变体 | 花费 | 展示 | 点击 | 点击率 | 加购 | 订单 | 结论 |
| --- | --- | --- | --- | --- | --- | --- | --- |
- 结论：{赢家 / 无明显差别 / 数据不足继续跑}
- 只适用于：{这次的受众和版位}
- 下一轮：用 {赢家} 当对照，测 {画面}
```

## 来源

- [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads)（MIT，Copyright (c) 2026 Daniel Agrici (AgriciDaniel)）：`skills/ads-creative` 素材盘点维度、`skills/ads-test` 读数前先核对分组和数据完整性

> 文件后缀以实际下载结果为准（.jpg / .png / .webp），记录时照 `manifest.json` 里的路径填。
