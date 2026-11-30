# 场景库

挑一个场景种子，填进提示词的 `Setting:`。每个场景配 2–4 个道具即可。

## 一、按品类的使用场景

| 品类 | 场景种子（英文直接用） | 道具建议 |
| --- | --- | --- |
| 厨房 / 食品 | marble countertop by a window, morning light, fresh ingredients, light steam | 砧板、新鲜食材、木勺 |
| 浴室 / 美妆 | stone vanity with botanical elements, soft towel, water droplets, eucalyptus sprig | 毛巾、绿植、小镜子 |
| 书桌 / 数码 | oak desk, laptop edge, notebook, warm lamp, evening | 笔记本、咖啡杯、绿植 |
| 户外 | granite rock on a hiking trail / picnic blanket / beach at golden hour | 背包、登山杖、野餐篮 |
| 健身 | gym bench, towel, dumbbells, cool daylight | 毛巾、哑铃、运动水壶 |
| 卧室 / 家居 | linen bedding, side table, plant, soft afternoon light | 台灯、书、香薰 |
| 服装 | urban street or boutique fitting room, model wearing the item | 包、太阳镜（只在用户确认时） |
| 宠物 | cozy living room floor, pet resting nearby, soft daylight | 宠物垫、玩具（宠物姿态舒适） |
| 母婴 | bright nursery, soft pastel textiles, safe usage | 毛毯、绘本（儿童安全使用） |
| 汽车用品 | clean car interior, natural daylight through windshield | 手机支架、钥匙 |

## 二、氛围变体（叠加在场景上）

| 变体 | 场景 | 光线 | 情绪 |
| --- | --- | --- | --- |
| 清晨 | bright room with sunlight streaming through window | soft morning golden light | fresh, clean, new beginning |
| 温馨 | warm cozy interior, soft textiles, candles | warm ambient lighting, soft golden tones | comfortable, intimate |
| 户外自然 | outdoor natural setting, organic elements | golden hour natural sunlight | natural, free, adventurous |
| 高级奢华 | luxury spa or hotel, marble and gold fixtures | cinematic lighting, warm color grading | premium, sophisticated |

## 三、平铺图（俯拍）

```text
Flat lay photography, top-down view. {PRODUCT IDENTITY LOCK}
Product as hero at bottom center, surrounded by {curated complementary objects}.
Background: {ivory linen texture | light oak board | terrazzo}. Palette: {ivory, blush, champagne gold, sage green}.
Soft natural window light from top-left at 45 degrees. Editorial photography, no text, no watermark.
```

| 品类 | 平铺内容 |
| --- | --- |
| 美妆 | 护肤步骤平铺、打开的瓶罐露出质地、植物元素 |
| 食品 | 食材铺开、新鲜农产品、厨房小工具 |
| 服装 | 衣服 + 配饰 + 鞋，按造型摆放，看得到面料纹理 |
| 家居 | 装饰小物、材质样本，体现生活方式 |

## 四、细节微距图

```text
Macro product photography, extreme close-up on {focus area}. {PRODUCT IDENTITY LOCK}
Visible {texture: fabric weave | brushed metal grain | cream texture | stitching}.
Soft directional lighting that reveals texture, dedicated macro lens look, shallow depth of field. No text.
```

| 品类 | 看什么 |
| --- | --- |
| 美妆 | 膏体质地、珠光颗粒、瓶身反光 |
| 数码 | 接口精度、表面工艺、按键细节 |
| 食品 | 食材纹理、切面、新鲜度 |
| 服装 | 面料织纹、缝线、五金 |
| 饰品 | 切面、金属光泽、扣件 |

手出现在微距里时，写真实皮肤（看得到指节纹路、自然肤色），不要磨皮。

## 五、奢华氛围图

```text
Luxury product photography with atmospheric effects. {PRODUCT IDENTITY LOCK}
Product on a polished {obsidian | black marble} platform, {wisps of smoke | floating petals | light particles}.
Dramatic golden rim light from upper-left, cool blue backlight, infinite dark background with subtle gradient.
```

| 变体 | 元素 |
| --- | --- |
| 花境 | 漂浮花瓣、柔焦 |
| 烟雾 | 多层烟雾，颜色呼应商品 |
| 金色 | 金色粒子、暖光 |
| 冰晶 | 冰块、冷色水珠 |

适合香水、护肤、首饰、酒类礼盒、巧克力等。

## 六、节日 / 礼盒场景

| 节日 | 元素 |
| --- | --- |
| 圣诞 | 松枝、红丝带、暖色光斑 |
| 春节 | 红金配色、中国结、灯笼、剪纸纹样（点到为止） |
| 情人节 | 玫瑰、粉色、丝带 |
| 母亲节 | 花束、贺卡、柔和暖光 |
| 万圣节 | 南瓜、暖橙色灯光 |
| 夏日 | 冰块、薄荷叶、阳光、水花 |
| 秋日 | 枫叶、暖毯、肉桂、窗光 |

礼盒场景模板：

```text
Festive gift set scene photography. {PRODUCT IDENTITY LOCK}
Open gift box presenting the product, ribbon, greeting card, {festival} props scattered around.
Warm celebratory gifting atmosphere, editorial gift photography.
Product appearance unchanged; product remains the focal point, props are background only.
```

节日元素只放在环境里，**不要把商品本身染成节日色**（电子产品尤其注意）。

## 七、常见翻车

| 翻车 | 修复写法 |
| --- | --- |
| 商品边缘白边、光晕 | `no edge halo, clean natural edges` |
| 阴影方向和环境光不一致 | `contact shadow matching the scene's light direction` |
| 商品反光不随环境变（漂浮感） | `matching ambient reflection on the product` |
| 节日道具喧宾夺主 | `props are background only, product remains the focal point` |
| 人物假脸、手指畸形 | 只露手或背影；写 `anatomically correct hands, natural skin texture` |

## 来源

- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)（MIT）：`skills/lifestyle-scene` 场景库
- [buluslan/gpt-image2-ecommerce](https://github.com/buluslan/gpt-image2-ecommerce)（MIT）：`references/scenarios/lifestyle-scene.json`、`flat-lay.json`、`detail-macro.json`、`luxury-atmospherics.json`、`gift-set.json`、`seasonal-campaign.json`、`edit-seasonal.json`
