# 示例流程

三个流程都可以直接对 Agent 说，也可以自己在终端照着跑。下面假设 skills 装在 `~/.claude/skills`，并且**一直在你自己的工作目录里运行**（图片、下载目录等相对路径都按工作目录算）。命令里的 `<图片模型>`、`<视频模型>` 换成 `models` 当时返回的 id。所有扣费命令不加 `--yes` 只预览报价。

```bash
JG="python3 $HOME/.claude/skills/jiguang-ai/scripts/jiguang.py"
$JG check
```

## 1. 照着爆款给自己的商品出一条视频

```bash
$JG breakdown ./viral.mp4 --wait --out out/brk                         # 先预览：按拆解单价扣积分
$JG breakdown ./viral.mp4 --yes --wait --out out/brk                   # 确认后提交
$JG clone-plan --breakdown brk_123 --product-name 保温杯 \
  --selling-points "316 不锈钢内胆
冰块放一夜还在" --language en --seconds 10 \
  --product-image ./cup.jpg --wait --out out/plan                      # 不扣积分，占每日改写次数
$JG models --type video                                                # 挑支持 10 秒、9:16 的模型
$JG render-plan out/plan.json --model <视频模型>                        # 预览报价
$JG render-plan out/plan.json --model <视频模型> --yes --wait --download out/
```

想改镜头：`clone-plan ... --current-file out/plan.json --instruction "开头换成痛点提问"`；只改第 2 个镜头再加 `--shot-index 1`。

## 2. 一张商品照做一整套主图

```bash
$JG models --type image
# 让 Agent 先策划：1 张白底 + 5 张副图的画面和文案，写成 jobs.json（相对路径按 jobs.json 所在目录找），例如：
cat > jobs.json <<'JSON'
[
  {"name": "01-white", "model": "<图片模型>", "images": ["./cup.jpg"], "params": {"aspect_ratio": "1:1"},
   "prompt": "保留参考图中的保温杯，只把背景换成纯白 #FFFFFF，正面居中，占画面约 85%，柔和棚拍光，无文字无水印，商品形状颜色 Logo 与参考图完全一致"},
  {"name": "02-scene", "model": "<图片模型>", "images": ["./cup.jpg"], "params": {"aspect_ratio": "1:1"},
   "prompt": "参考图中的保温杯放在清晨办公桌上，旁边一杯冰块，自然窗光，浅景深，商品与参考图完全一致"}
]
JSON
$JG batch jobs.json                                                    # 预览数量和总价
$JG batch jobs.json --yes --wait --download out/                       # 确认后提交，下载目录里有 manifest.json
python3 $HOME/.claude/skills/jiguang-white-bg-main-image/scripts/check_main_image.py out/01-white.png   # 需 pillow numpy
```

## 3. 主图变 15 秒带货视频

```bash
# 1) 每张图出一个 5 秒镜头（jiguang-image-to-video 会帮你写镜头提示词；带图要选 first-frame / reference 模式）
$JG generate --model <视频模型> --image out/01-white.png \
  --prompt "参考图作为首帧，镜头缓慢推近，柔和光斑从左扫到右，商品保持不变" \
  --param duration=5 --param aspect_ratio=9:16 --yes --wait --download clips/ --name shot1
# 2) 写 storyboard.json：shots 里用 "video": "clips/shot1.mp4"，再配 line / sub / title / cta
# 3) 本地剪成片（需 ffmpeg 含 libass，pip install pillow numpy edge-tts）
python3 $HOME/.claude/skills/jiguang-video-assemble/scripts/assemble.py storyboard.json -o out/video.mp4
```
