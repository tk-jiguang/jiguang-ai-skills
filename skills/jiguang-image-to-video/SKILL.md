---
name: jiguang-image-to-video
description: "主图转视频：把商品主图 / 白底图 / 场景图用极光 AI 的视频模型做成 4–15 秒会动的商品镜头或整条展示视频（开箱、试穿、使用演示、对比），先锁定商品外观防变形，按模型的生成模式、参考图上限、时长组合挑模型，报价确认后出片。Use when the user says 主图视频, 图生视频, 让主图动起来, 商品视频, 产品展示视频, 开箱视频, 试穿视频, image to video, animate product photo, product video from images, first frame, 首帧, 首尾帧."
license: MIT
metadata:
  author: tk-jiguang
  version: "1.0.0"
---

# 主图转视频 · Image → Video

把静态商品图变成会动的镜头：每张图配一条只写「变化」的提示词，商品外观先锁死，再交给极光 AI 的视频模型出片。可以只做 1 个镜头，也可以按镜头模板做一整条开箱 / 试穿 / 演示视频。

> 属于 [jiguang-ai-skills](https://github.com/tk-jiguang/jiguang-ai-skills) · 出图出视频由 [极光 AI](https://vi.91jiguang.com) 提供
>
> 命令里的 `scripts/` 指本 skill 目录下的 scripts 文件夹。请在用户的工作目录里运行并写全路径（例如 `python3 ~/.claude/skills/jiguang-image-to-video/scripts/jiguang.py`，以实际安装位置为准），这样 `--image`、`--download` 等相对路径都按用户的工作目录算。

## 一句话用法

```text
用 jiguang-image-to-video 把 ./product/white.jpg 做成 5 秒 9:16 的主图视频，镜头缓慢推近
这 4 张图做一条 15 秒的开箱视频，TikTok 竖屏
白底图当首帧、场景图当尾帧，做一个从棚拍过渡到户外的镜头
```

## 输入

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| 商品图 | 是 | 1–N 张，白底图、场景图、细节图都行，越清晰越好（短边 ≥1000px 最稳） |
| 平台 / 画幅 | 否 | TikTok Shop / 抖音信息流 9:16；主图视频常用 1:1 或 3:4；默认 9:16 |
| 时长 | 否 | 单镜 4–6 秒；整条 10–15 秒 |
| 卖点 / 风格 | 否 | 最多 3 个卖点；清爽 / 高级 / 活力 |
| 想要的形式 | 否 | 单镜头 / 开箱 / 试穿 / 使用演示 / 对比，模板见 [references/shot-templates.md](references/shot-templates.md) |

## 步骤

1. **商品一致性锁（必做）**：看图写下形状、颜色、Logo / 文字、材质、配件，之后每条提示词都带上：

   ```text
   商品锁定：高瘦哑光鼠尾草绿保温杯，原木色竹盖带黑色提绳，杯身上部有白色小字 "AURA"。每一帧保持形状、颜色、Logo、比例与参考图完全一致。
   ```

2. **给每张图定一个镜头角色**（一张图只做一件事）：

   | 图类型 | 推荐镜头 | 动作 |
   | --- | --- | --- |
   | 白底主图 | 缓慢推近 / 小角度环绕 | 商品不动，光影扫过 |
   | 场景图 | 轻微横移 / 手部入画 | 拿起、倒水、放进包里 |
   | 细节图 | 微距推近 | 光斑划过材质纹理 |
   | 卖点 / 带字图 | 静止或极慢推 | 文字区域尽量不动 |

3. **挑模型**（不扣费）：`python3 scripts/jiguang.py models --type video`，按下面「挑模型」选，`model <id>` 看清参数。
4. **写提示词**：主体 → 动作 → 运镜 → 光线 → 约束。图生视频**只写变化**，不要重新描述整张图（模型会「重画」商品）。动作越小，商品越稳。
5. **报价 → 确认 → 出片**：

   ```bash
   python3 scripts/jiguang.py generate --model <视频模型 id> --prompt-file shot1.txt --image ./product/white.jpg \
     --param duration=5 --param aspect_ratio=9:16                 # 预览：参数 + 预计积分
   python3 scripts/jiguang.py generate --model <视频模型 id> --prompt-file shot1.txt --image ./product/white.jpg \
     --param duration=5 --param aspect_ratio=9:16 --yes --wait --download out/clips --name shot1
   ```

   有 `mode` 参数的模型加 `--param mode=first-frame`（或 `reference` / `first-last-frame`）。多个镜头写 `jobs.json` 用 `batch` 一次预览总价。
6. **检查结果**：商品有没有变形、Logo 是否糊、手是否正常。不行就减小动作、换模型或换参考图，再出一版（加 `--variant 2`）。
7. **接下游**：多个镜头拼成一条、加配音字幕 → `jiguang-video-assemble`；导出各平台 → `jiguang-platform-export`。

## 挑模型

模型、参数、价格都以 `models` / `model <id>` 返回为准。看这几项：

| 看什么 | 在哪看 | 怎么选 |
| --- | --- | --- |
| 生成模式 | 参数 `mode` 的选项；`input.modes` 里每种模式的图片数量 | `first-frame`：图就是第一帧，商品最稳；`first-last-frame`：两张图，第 1 张首帧、第 2 张尾帧；`reference`：参考图生成，商品可以换场景出现；`text-to-video`：不传图，只适合氛围镜头。没有 `mode` 参数的模型，传的图都当参考图 |
| 参考图上限 | `models` 输出的「参考图≤N」；`input.images.min_short_side` 等 | 张数不能超；图太小会被拒 |
| 时长 | 参数 `duration` 的选项 + `parameter_constraints.allowed_combinations` | 有些模型某个比例不支持最短时长，`generate` 预览时会提示组合不支持 |
| 比例 | 参数 `aspect_ratio` | 要 1:1 / 3:4 主图视频时，有的模型只有 16:9 / 9:16 |
| 价格 | `quote` | 同参数下比较 2–3 个候选，告诉用户差价 |

```bash
python3 scripts/jiguang.py quote --model <id> --param duration=5 --param aspect_ratio=9:16 --param mode=first-frame
```

部分模型会自带声音，以实际结果为准；要统一配音和字幕，交给 `jiguang-video-assemble`。

## 提示词模板

**首帧 / 参考图生视频（中文）**

```text
以参考图为第一帧。{商品锁定}
镜头：{缓慢推近 / 从左向右平移 / 低角度环绕 30°}，运动平稳，不抖动。
画面动作：{冰块落入杯中溅起细小水花 / 一只手从画面右侧入画拿起杯子 / 柔和光斑从左扫到右}。
光线：{明亮自然光 / 柔和棚拍光，浅景深}。
要求：商品形状、颜色、Logo 与参考图完全一致；不新增文字；不出现其他品牌；手部自然、五指正常。
```

**English**

```text
Use the reference image as the first frame. {product lock}
Camera: {slow push-in | gentle left-to-right truck | 30° low-angle orbit}, smooth, no shake.
Action: {ice cubes drop into the bottle with a small splash | a hand enters from the right and lifts the bottle}.
Lighting: {bright natural daylight | soft studio light, shallow depth of field}.
Keep the product's shape, colour and logo identical to the reference. No new text, no other brands, natural hands.
```

**首尾帧**：首帧白底图、尾帧场景图，提示词只写「从棚拍过渡到户外场景，商品保持不变，镜头缓慢拉远」。

**约束写成正向句**（多数模型没有负面提示词参数）：「商品始终保持与参考图相同的形状、颜色和 Logo」「画面中不出现任何文字」。

更多：运镜词表、开箱 / 试穿 / 使用演示 / 对比的整条模板、按模式改写规则，见 [references/shot-templates.md](references/shot-templates.md)。

## 调用极光 AI

| 做什么 | 命令行（本目录 `scripts/jiguang.py`） | MCP 工具（已配置 `ai-media` 时） |
| --- | --- | --- |
| 检查 Key | `python3 scripts/jiguang.py check` | `list_video_models` |
| 查视频模型 | `python3 scripts/jiguang.py models --type video` | `list_video_models` |
| 看参数 | `python3 scripts/jiguang.py model <id>` | 同上返回里看 |
| 报价 | `python3 scripts/jiguang.py quote --model <id> --param k=v` | 按 `pricing.rules` 算 |
| 单镜出片 | `python3 scripts/jiguang.py generate --model <id> --prompt-file p.txt --image 图 --param k=v [--yes --wait --download out/clips]` | `create_video_generation`（`confirmed: true` + 固定 `idempotency_key`）→ `get_generation` |
| 多镜批量 | `python3 scripts/jiguang.py batch jobs.json [--yes --wait --download out/clips]` | 逐个创建 |
| 查任务 | `python3 scripts/jiguang.py status gen_… --wait --download out/clips` | `get_generation` |
| 放进画布 | `python3 scripts/jiguang.py canvas --title … --generation gen_…` | `create_canvas` + `import_generation_to_canvas` |

- 视频比图片贵：不带 `--yes` 只预览，先把模型、时长、预计积分告诉用户，同意后再提交。
- 参考图是网络链接就直接传 `--image 链接`；本地图会自动上传（单张 ≤20MB）。
- 没有 Key：请用户到 <https://vi.91jiguang.com/developer> 创建，再运行 `python3 scripts/jiguang.py set-key`。
- 视频一般要几分钟，超时用 `status gen_… --wait` 接着等，不要重新提交；失败积分自动退回。

## 检查清单

- [ ] 每条提示词都带商品锁定，或「只写变化」
- [ ] 一个镜头只有一个主要动作、一个运镜；商品本身动得越少越好
- [ ] 卖点图 / 带字图只用静止或极慢运镜
- [ ] 画幅符合平台；时长、比例、模式在所选模型的支持范围内
- [ ] 出片前报了价，用户同意
- [ ] 结果已下载；商品没变形、Logo 清楚、手部正常

## 常见问题

| 问题 | 修复 |
| --- | --- |
| 商品变形 / Logo 糊 | 减小动作，改成「镜头移动，商品静止」；换 `first-frame` 模式；参考图换清晰白底图 |
| 手部畸形 | 去掉手部动作，或让手只在画面边缘出现一下 |
| 画面闪烁 | 缩短时长、减小运动幅度、去掉夸张光效 |
| 模型自己写了乱码文字 | 提示词加「画面中不出现任何文字」；字幕花字后期加 |
| 颜色漂移 | 提示词写出颜色名，要求与参考图颜色完全一致 |
| 提示参数组合不支持 | `model <id>` 看 `allowed_combinations`，换时长 / 比例，或换模型 |
| 想要 1:1 但模型没有 | 换支持 1:1 的模型；或出 9:16 后用 `jiguang-platform-export` 模糊填充导出 1:1 |

## 效果示例

<img src="https://raw.githubusercontent.com/tk-jiguang/jiguang-ai-skills/main/docs/media/demo-zh.webp" width="220">

成片里的三段镜头都是用商品图做参考生成的，提示词见 [3-video-clips.jobs.json](https://github.com/tk-jiguang/jiguang-ai-skills/blob/main/examples/demo-blender/3-video-clips.jobs.json)。

<sub>虚构商品，画面均为 AI 生成，卖点仅作演示。</sub>

## 致谢

- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT）：`image-to-video-shots` 的商品一致性锁、镜头角色表与提示词模板；`multi-model-shot-prompts` 的通用骨架、运镜词表和按输入模式改写规则；`unboxing-comparison-review` 的开箱 / 对比结构与公平对比规则
