# 广告图规则

## 一、平台风格

| 平台 | 调性 | 制作感 | 有效做法 | 文字 | 避免 | 素材寿命 |
| --- | --- | --- | --- | --- | --- | --- |
| TikTok | 「不像广告」、真实 | 画面低精致、信息密度高 | 口语化、开箱、手持实拍感（不冒充真实买家） | 原生字幕风格、短句 | 过度精致、二维码、其他平台水印；**以「真实感」为借口丢掉品牌和商品信息** | 3–7 天，每周 2–3 个新版本 |
| Instagram | 精致、向往感 | 中高 | 升级版用户内容、商品融入生活、轮播 | 清晰粗体字 | 图库照片、小字、横图 | 2–4 周 |
| Facebook | 信息直给 | 中 | 问题-解决、前后对比、层级清楚 | 标题和描述主要放图下方 | 过度艺术化、看不出价值 | 3–6 周 |
| Pinterest | 灵感、平静 | 高审美 | 向往场景、柔光、步骤图 | 极少文字（≤10 词） | 硬推销、画面杂乱 | 数周到数月 |
| 谷歌展示广告 | 干净、商品为主 | 中 | 单个商品 + 干净背景 + 自然阴影 | **图上不放文字**（违规会被拒） | 文字、Logo、按钮 | 4–8 周 |
| YouTube 缩略图 | 抓眼 | 中高 | 焦点 + 高对比 + 3–5 个词 | 超大粗体 + 投影 | 开头太慢、小字 | 2–4 周 |

### TikTok 的「悖论」

画面要低精致（手机实拍感、自然光、不完美构图），**但信息要完整**：品牌名、商品名、卖点、行动号召四样都要在。常见失败是看到「要原生感」就把品牌信息删掉，或看到「信息要全」就做得太精致像硬广。

## 二、提示词禁用词

这些词写进提示词，模型会把假的平台界面、水印或截图元素画进图里。它们可以出现在你和用户的沟通里，但**不要出现在发给模型的提示词里**：

| 类别 | 词 |
| --- | --- |
| 平台名 | instagram、ig、facebook、fb、tiktok、youtube、linkedin、pinterest、twitter、x、小红书、xiaohongshu、rednote |
| 广告界面 | ad、advertisement、sponsored、promoted、feed ad、story ad、reel ad、like button、share button、comment section、follow button、boost post |
| 工具/品牌 | meta、google ads、canva、figma、adobe、photoshop |

替代写法：「TikTok 信息流广告」→ `vertical 9:16 product image for a short-video shopping feed`；「小红书封面」→ `lifestyle note cover, 3:4 portrait`；「IG 快拍」→ `vertical 9:16 story-format image`。

例外：用户自己的品牌名、标语、按钮文字、价格优惠，原样放进引号里，不受这条限制。

## 三、多平台出图

同一个创意发多个平台时：

1. **核心信息一致**：同样的品牌名写法、同一个商品当主角、同样的价值主张、同样的行动语义。
2. **风格按平台重做，不是简单裁切**：TikTok 版手机实拍感竖图；IG 版精致；谷歌展示版无字干净横幅。
3. **文字长度按平台改写**，不要硬截断。

## 四、合规

- 价格、折扣、活动时间只用用户确认的；不确定就不上图，等用户确认后再加。
- 不用绝对化用语（最、第一、顶级、100%、全网最低）；不贬低具名竞品。
- 不生成假的评价截图、星级、销量、「买家秀」冒充真实用户；社会证明只能用真实数据。
- 人物用 AI 虚拟人，不模仿明星或真实个人；AI 生成内容按平台和市场要求标注。
- 医疗、减肥、美白等功效承诺不上图（只写外观性描述）；不画没有证书的认证标志。

## 来源

- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT）：`product-shots-ad-creative/references/platform-style-profiles.md`、`banned-words.md`、`multi-platform-output.md`、`ad-objective-rules.md`、`composition-patterns.md`
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/platform-constraints.md`（违规元素与 AI 标注）
