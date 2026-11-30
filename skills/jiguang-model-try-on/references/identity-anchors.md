# 一致性锚点：衣服、模特、风格

多张模特图看起来「不像同一组」，几乎都是因为每张提示词描述得不一样。把下面三段写好后，**每张图逐字复用**，只改镜头、姿势、裁切。

## 一、服装一致性锁

```text
GARMENT IDENTITY LOCK:
- Colour: <颜色名 + 色值，如 dusty rose (#C98B8B); 拼色写清每块颜色>
- Fabric: <面料与质感，如 lightweight crinkled chiffon, slightly sheer>
- Cut & fit: <版型，如 A-line midi dress, relaxed fit, mid-calf length>
- Neckline / sleeves / hem: <如 V-neck, short flutter sleeves, ruffled hem>
- Print / pattern: <图案、大小、位置，如 small white ditsy floral all-over>
- Logo & text: <准确拼写、位置、颜色；没有就写 none>
- Trims: <拉链、纽扣、绳带、腰带及颜色>
- Do NOT add: <原图没有的口袋、配饰、Logo>
```

规则：只写服装图里看得到的。看不到背面就不写背面细节，也不出背面镜头（或请用户补拍）。

## 二、模特身份锚点

有模特参考图时，从图里逐项提取；没有参考图时，按用户要求逐项写，写完整套复用。

| # | 锚点 | 必填 | 写什么 |
| --- | --- | --- | --- |
| 1 | 模特参考图 | 有就传 | 作为参考图传入（只能是 AI 模特或有授权的人像） |
| 2 | 发色 | ✅ | 具体色相，如 dark brown with warm undertones |
| 3 | 发型结构 | ✅ | 扎/披/盘、蓬松度、纹理、分缝，如 low sleek bun, center part |
| 4 | 发饰 | 可选 | 类型、颜色、位置；没有写 none |
| 5 | 肤色与特征 | ✅ | 肤色 + 雀斑、痣等特征 |
| 6 | 眼睛 | ✅ | 虹膜颜色 |
| 7 | 脸型 | ✅ | 脸部结构描述 |
| 8 | 搭配 | ✅ | 除商品外的其他穿搭（下装、鞋）及颜色 |
| 9 | 包 | 可选 | 没有写 none |
| 10 | 首饰 | 可选 | 没有写 none |
| 11 | 其他配饰 | 可选 | 没有写 none |
| 12 | 背景色 | ✅ | 如 light cream studio #F1EEE9 |
| 13 | 摄影风格 | ✅ | 光线、质感、调色的完整描述 |
| 14 | 比例 | ✅ | 默认 3:4 |

写成一段：

```text
MODEL IDENTITY: a natural-looking {region} {gender} in their {age}s, {body type};
hair {HAIR_COLOR}, {HAIRSTYLE}; {HAIR_ACCESSORIES}; skin {SKIN_TONE}; eyes {EYE_COLOR}; face {FACE_SHAPE};
styled with {OUTFIT other than the product}; bag {BAG}; jewelry {JEWELRY}.
```

## 三、四条硬规则

1. **发型结构不能变**：扎起来的头发在每个角度都还是扎着。每条提示词写 `{HAIRSTYLE} intact, no loose hair`；背面和侧面镜头再加 `no reinterpretation`（这两个角度最容易露馅）。
2. **配饰跟着参考图走**：参考里有、镜头也拍得到 → 保留；参考里没有 → 绝不添加；镜头拍不到 → 写「画面不到，不出现」。
3. **裁切边界是硬规则**：「到大腿中部」就意味着膝盖、小腿、脚不能入画；「到胸口」就不出现腹部。用「到哪为止 + 哪些部位不出现」两句写。
4. **风格整套统一**：同一段摄影风格描述逐字复用，没有哪一张更干净、更锐或对比更强。默认一次批量出完，避免分几次出导致漂移。

## 四、风格锁示例

```text
STYLE LOCK: seamless light warm-grey backdrop #EDEBE8; large softbox front-left 45°, white fill from right,
soft floor shadow; 85mm lens look, f/8, eye level; neutral colour grading, natural skin texture.
```

可选风格：

| 风格 | 描述 |
| --- | --- |
| 干净棚拍 | 浅灰或白色无缝背景，柔光箱，中性调色（电商最通用） |
| 柔和胶片 | 低对比、柔和高光、轻微颗粒、暖色偏移 |
| 硬闪杂志感 | 直闪、清晰阴影、高饱和（适合潮牌） |
| 街拍 | 城市街道、自然日光、浅景深 |

用户没指定时，给 2–3 个风格让用户选，不要自己默认。

## 五、伦理

- 只用 AI 虚拟模特，或用户明确拥有肖像授权的人像；拒绝模仿明星、网红或任何可识别的真实人物。
- 身材比例自然，不性感化；卖多尺码时提供不同身材。
- AI 人物图片（包括只露手、背影）发布时，按平台和目标市场要求做 AI 生成内容标注。

## 来源

- [motiful/product-shots](https://github.com/motiful/product-shots)（MIT）：`product-shots-multi-angle/references/variables-and-workflow.md`（14 个变量）、`hard-constraints.md`（发型、配饰、裁切、风格统一、单批生成）
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/model-try-on`（服装锁、伦理）、`skills/multi-angle-set`（set lock）
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/platform-constraints.md`（AI 人物标注、真人肖像红线）
