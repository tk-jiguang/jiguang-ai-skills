# 拆解模板与字段对照

## 一、极光拆解结果 → 拆解表

`breakdown --out` 保存的 `.json` 里，`result` 的字段（以接口实际返回为准）：

| 字段 | 含义 | 填到哪里 |
| --- | --- | --- |
| `summary` | 一句话总结 | 一句话判断 |
| `language` / `market` / `category` | 口播语言 / 市场 / 品类 | 基本信息 |
| `product` | 原片卖的是什么 | 基本信息 |
| `format` | 口播讲解 / 模特试穿 / 开箱 / 使用演示… | 基本信息 |
| `hook_type` / `hook` / `hook_line` | 钩子类型 / 钩子画面 / 钩子台词 | 8 维 #1、#2 |
| `segments[]` | 分段：`start` `end` `role` `visual` `camera` `voiceover` `voiceover_zh` `subtitle` | 5-beat 时间轴、拉片表 |
| `selling_points[]` | `point` 卖点 + `evidence` 怎么证明 | 8 维 #6 |
| `cta` | 行动号召 | 8 维 #7 |
| `voice` / `music` / `sound_effects` | 配音风格 / 音乐 / 音效 | 8 维 #4、拉片表声音列 |
| `text_style` | 花字字幕风格 | 8 维 #5 |
| `people` / `face_visible` | 出镜人物 / 是否露脸（null=没判断出） | 复刻时决定要不要人物图 |
| `audio_heard` | false = 这次只看了画面没听到声音 | 限制 |
| `pacing` | 节奏 | 8 维 #3、#4 |
| `reusable_structure` | 可复用结构 | 8 维 #8、可复用清单 |
| `remake_tips[]` | 复刻建议 | 复刻建议 |

外层还有 `id`（`brk_…`）、`status`、`duration_seconds`、`credits`、`credits_refunded`、`markdown`。

## 二、5-beat 归并规则

| 原片 `role` 常见写法 | 归到 |
| --- | --- |
| 钩子、开场、吸睛、反差开头 | Hook |
| 痛点、问题、旧方案失败、吐槽 | Problem |
| 产品亮相、介绍、是什么 | Solution |
| 卖点、演示、对比、细节、测试、使用场景、评价 | Proof |
| 行动号召、引导下单、优惠、关注 | CTA |

一个 beat 可能对应多段；某个 beat 完全没有，写「无」，并在结论里说明（例如「没有 Problem，直接结果先行」）。

## 三、镜头级拉片表

完整版（用户要详细报告时）：

| 排序 | 镜号 | 时间码 | 时长秒 | 画面 | 景别 | 内容/动作 | 台词/字幕 | 声音 | 机位角度 | 镜头运动 | 转场 | 情绪作用 | 叙事作用 | 生成提示词 |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

压缩版（默认）：

| 镜号 | 时间码 | 画面/动作 | 景别/运镜 | 台词/字幕摘要 | 情绪作用 | 叙事作用 | 可复用生成提示 |
| --- | --- | --- | --- | --- | --- | --- | --- |

规则：

- 「台词/字幕摘要」写中文意思（`voiceover_zh`），不要大段照抄原文。
- 「可复用生成提示」写**结构性**描述（「手部入画拿起商品，缓慢推近，明亮自然光」），不写原片独有的人物、品牌、场景细节。
- 极光拆解按段落给结果，不保证逐刀切镜。段落内部有明显多个镜头时可以拆开写，但时间码要标「约」。
- 用户要逐帧级别的拉片：用 ffmpeg 自己抽帧看（`ffmpeg -i 原片.mp4 -vf fps=1 frames/%03d.png`），时间码以抽帧为准。

## 四、爆款机制字段

整理「为什么爆」时，从这些角度挑相关的写，不必全写：

| 角度 | 说明 |
| --- | --- |
| 钩子类型 | 反常识 / 痛点反问 / 结果先行 / 冲突悬念 / 情绪共鸣 / 视觉奇观 / 身份代入 |
| 情绪驱动 | 焦虑 / 好奇 / 爽感 / 羡慕 / 信任 / 松弛 |
| 观众得到什么 | 看完能学到、省到、避开什么 |
| 信息差 | 开头埋下、后面才解答的点 |
| 节奏 | 快切 / 三段式 / 日常流 / 递进证明 / 反转 |
| 信任信号 | 过程展示、前后对比、真实使用、细节特写 |
| 评论触发 | 会让人在评论区讨论的问题或立场 |
| 转化动作 | 小黄车 / 搜同款 / 评论区 / 关注 |

## 五、给后续 Agent 的 brief.json

```json
{
  "source": {
    "name": "", "breakdown_id": "brk_…", "duration_sec": 0, "market": "", "category": "",
    "extraction_method": "jiguang_breakdown | manual_transcript | manual_description",
    "confidence": "high | medium | low",
    "limitations": []
  },
  "analysis_summary": "",
  "viral_pattern": {
    "hook_type": "", "emotion_driver": "", "audience_promise": "", "curiosity_gap": "",
    "rhythm": "", "trust_signals": [], "comment_trigger": "", "conversion_move": ""
  },
  "beats": [
    {"beat": "Hook", "time_range": "0-3s", "job": "", "visual": "", "line_zh": ""}
  ],
  "shots": [
    {"shot_id": "S001", "timecode": "00:00-00:03", "duration_sec": 3, "visual": "", "shot_size": "",
     "camera": {"angle": "", "movement": ""}, "dialogue_zh": "", "emotional_function": "",
     "narrative_function": "", "generation_prompt": "", "confidence": "high"}
  ],
  "reusable": [],
  "not_reusable": [],
  "remake_tips": []
}
```

## 六、可复用 vs 不可复用

| 可以复用（模式层面） | 必须改掉（表达层面） |
| --- | --- |
| 节拍结构、每段时长比例 | 原片画面、素材、配乐 |
| 钩子**类型**、证明**方式** | 口播原文、花字原句、独特的梗 |
| 镜头作用（特写→演示→场景） | 出镜人物的形象、品牌标识、店铺名 |
| 情绪弧线、信息密度 | 原片里的销量、评分、认证、测试数据 |
| CTA 形态 | 特别有辨识度的镜头顺序（照搬就是抄袭） |

## 七、多条横向对比

同品类拆了 3 条以上时，加一张对比表：

| 原片 | 时长 | 钩子类型 | 第一帧 | 证明方式 | CTA | 节奏 |
| --- | --- | --- | --- | --- | --- | --- |

最后总结「共同点」（大概率是这个品类的有效套路）和「差异点」（可以做 A/B 的变量）。
