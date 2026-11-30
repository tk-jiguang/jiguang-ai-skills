#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""上架前图片机检：尺寸、比例、体积、格式、透明通道、主图白底与商品占比。

只依赖 Pillow（pip install pillow），Python 3.9+。属于 jiguang-ai-skills（MIT）。

用法：
  python3 audit_images.py out/                         # 只看基础信息
  python3 audit_images.py out/ --platform amazon       # 按亚马逊规则检查，第一张（按文件名排序）当主图
  python3 audit_images.py out/ --platform tiktok-shop --main 01-white.jpg
  python3 audit_images.py a.jpg b.png --check-white    # 每张都查白底和占比
  python3 audit_images.py out/ --platform temu --json  # 给程序读

退出码：0 = 机检没发现硬伤；1 = 有 ✗（不合格）项；2 = 用法或输入有问题。

--platform 按「商品图组」（主图 + 副图，平台的轮播图位）检查；详情页长图、广告图、海报不是商品图组，
不要加 --platform，单独用 --check-white 或不加参数看基础信息。

注意：
- 规则数值整理自公开资料（来源写在每条规则后面），平台会改规则，上架前以各平台卖家后台的官方最新要求为准。
- 文字、Logo、水印、认证标志、商品是否和实物一致，像素层面查不出来，要人工逐张看。
"""
import argparse
import json
import os
import sys

try:
    from PIL import Image, ImageChops, ImageOps
except ImportError:  # pragma: no cover
    sys.exit("需要 Pillow：pip install pillow")

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff")
COMMON_RATIOS = [("1:1", 1.0), ("3:4", 3 / 4), ("4:3", 4 / 3), ("4:5", 4 / 5), ("2:3", 2 / 3), ("3:2", 3 / 2),
                 ("9:16", 9 / 16), ("16:9", 16 / 9), ("21:9", 21 / 9)]
FAIL, WARN, INFO = "fail", "warn", "info"

SRC_AMAZON = "亚马逊卖家后台商品图片指南（经 motiful/product-shots、xianyu110/ecommerce-image-skills 整理）"
SRC_AMAZON_ALPHA = "dlazy-ai/ecommerce-skills platform-specs.md"
SRC_TIKTOK = "TikTok Shop Product Listing Policy（经 Gayaya999/ecommerce-detail-page-generator 整理，核对于 2026-06-11）"
SRC_COMMUNITY = "dlazy-ai/ecommerce-skills platform-specs.md（运营经验值，非官方）"

# 每条规则：(检查项, 阈值, 级别, 说明, 来源)。官方明文的写 fail，经验值写 warn。
PLATFORMS = {
    "amazon": {
        "name": "亚马逊",
        "rules": [
            ("ratio", ["1:1"], WARN, "建议 1:1（非正方形会被居中裁切）", SRC_AMAZON),
            ("min_long", 500, FAIL, "最长边至少 500px", SRC_AMAZON),
            ("zoom_long", 1000, WARN, "最长边 ≥1000px 才能放大查看", SRC_AMAZON),
            ("recommend_long", 1600, WARN, "建议最长边 1600px 以上", SRC_AMAZON),
            ("max_long", 10000, FAIL, "最长边不超过 10000px", SRC_AMAZON),
            ("formats", ["JPEG", "PNG", "TIFF", "GIF"], FAIL, "格式 JPEG / PNG / TIFF / GIF（JPEG 优先）", SRC_AMAZON),
            ("max_mb", 10, WARN, "单张建议不超过 10MB", SRC_COMMUNITY),
            ("no_alpha", True, WARN, "不要透明背景（透明像素可能被转成黑色），压平成白底再传", SRC_AMAZON_ALPHA),
            ("main_white", 0.98, FAIL, "主图背景纯白 RGB(255,255,255)", SRC_AMAZON),
            ("main_fill", 0.85, FAIL, "主图商品占画面 ≥85%（按商品长边算）", SRC_AMAZON),
        ],
        "notes": ["亚马逊要求主图是商品真实照片，不能是插画或渲染图；不加文字、Logo、水印、边框（需人工确认）。"],
    },
    "tiktok-shop": {
        "name": "TikTok Shop",
        "rules": [
            ("ratio", ["1:1"], FAIL, "商品图为正方形", SRC_TIKTOK),
            ("min_side", 600, FAIL, "每张至少 600×600px", SRC_TIKTOK),
            ("recommend_long", 1600, WARN, "建议最长边 1600px 以上", SRC_COMMUNITY),
            ("max_mb", 5, WARN, "单张建议不超过 5MB", SRC_COMMUNITY),
            ("no_alpha", True, WARN, "不要透明背景，压平成白底再传", SRC_COMMUNITY),
            ("main_white", 0.98, FAIL, "主图为商品正面实拍、纯白背景", SRC_TIKTOK),
            ("max_count", 9, FAIL, "商品图最多 9 张", SRC_TIKTOK),
        ],
        "notes": ["TikTok Shop 不允许商品的数字渲染图，主图不得额外加 Logo、文字、边框、水印、图形；"
                  "图片只能展示买家实际收到的东西（需人工确认）。AI 生成的图有被判为渲染图的风险。"],
    },
    "temu": {
        "name": "Temu",
        "rules": [
            ("ratio", ["1:1"], WARN, "建议 1:1", SRC_COMMUNITY),
            ("min_long", 800, WARN, "最长边建议 ≥800px", SRC_COMMUNITY),
            ("recommend_long", 1350, WARN, "建议最长边 1350px 以上", SRC_COMMUNITY),
            ("max_mb", 3, WARN, "单张建议不超过 3MB", SRC_COMMUNITY),
            ("no_alpha", True, WARN, "不要透明背景", SRC_COMMUNITY),
            ("main_white", 0.98, WARN, "主图建议纯白背景", SRC_COMMUNITY),
            ("main_area", 0.70, WARN, "主图商品包围盒建议占画面面积 ≥70%", SRC_COMMUNITY),
        ],
        "notes": ["Temu 公开页面没有完整的图片规格，比例、文字、AI 图、数量、体积都要在卖家中心确认"
                  "（Gayaya999/ecommerce-detail-page-generator 整理）。同款多链接要注意主图差异化。"],
    },
    "shopee": {
        "name": "Shopee",
        "rules": [
            ("ratio", ["1:1"], WARN, "建议 1:1", SRC_COMMUNITY),
            ("min_long", 500, WARN, "最长边建议 ≥500px", SRC_COMMUNITY),
            ("recommend_long", 1024, WARN, "建议最长边 1024px 以上", SRC_COMMUNITY),
            ("max_mb", 2, WARN, "单张建议不超过 2MB", SRC_COMMUNITY),
            ("no_alpha", True, WARN, "不要透明背景", SRC_COMMUNITY),
            ("main_area", 0.55, WARN, "主图商品包围盒建议占画面面积 ≥55%", SRC_COMMUNITY),
        ],
        "notes": ["各站点要求不同，以 Shopee 卖家中心为准。"],
    },
    "taobao": {
        "name": "淘宝 / 天猫",
        "rules": [
            ("ratio", ["1:1"], WARN, "主图建议 1:1", SRC_COMMUNITY),
            ("min_long", 800, WARN, "最长边建议 ≥800px", SRC_COMMUNITY),
            ("recommend_long", 1200, WARN, "建议最长边 1200px 以上", SRC_COMMUNITY),
            ("max_mb", 3, WARN, "单张建议不超过 3MB", SRC_COMMUNITY),
            ("no_alpha", True, WARN, "不要透明背景", SRC_COMMUNITY),
            ("main_white", 0.98, WARN, "白底图位要纯白背景", SRC_COMMUNITY),
            ("main_area", 0.70, WARN, "白底图商品包围盒建议占画面面积 ≥70%", SRC_COMMUNITY),
        ],
        "notes": ["淘宝类目规则差异大，以千牛 / 商家后台为准；详情页按 750px 宽度制作（Gayaya999 整理）。"],
    },
}

DISCLAIMER = ("规则数值整理自公开资料，平台会改规则，上架前以各平台卖家后台的官方最新要求为准。"
              "文字、Logo、水印、认证标志、商品是否和实物一致，机检查不出来，请人工逐张看。")


def usage_error(message):
    """用法或输入有问题：退出码 2，和「有不合格项」的 1 区分开。"""
    print(message, file=sys.stderr)
    sys.exit(2)


def ratio_label(width, height):
    value = width / float(height)
    for label, target in COMMON_RATIOS:
        if abs(value - target) / target <= 0.01:
            return label
    return "%.3f:1" % value


def _border_boxes(width, height):
    band = max(1, min(int(round(min(width, height) * 0.02)) or 1, max(1, min(width, height) // 2)))
    return [(0, 0, width, band), (0, height - band, width, height),
            (0, band, band, height - band), (width - band, band, width, height - band)]


def _background_color(small):
    """边缘一圈里出现最多的颜色（按 16 级量化分桶后取平均），当作背景色。"""
    buckets = {}
    for box in _border_boxes(*small.size):
        for pixel in small.crop(box).getdata():
            key = (pixel[0] // 16, pixel[1] // 16, pixel[2] // 16)
            entry = buckets.setdefault(key, [0, 0, 0, 0])
            entry[0] += 1
            entry[1] += pixel[0]
            entry[2] += pixel[1]
            entry[3] += pixel[2]
    count, red, green, blue = max(buckets.values(), key=lambda e: e[0])
    return (red // count, green // count, blue // count)


def analyse_pixels(img, tolerance, product_threshold=18):
    """返回 (边缘白色占比, 商品长边占比, 商品包围盒面积占比, 背景色)。在缩小图上计算，速度快。

    白色占比看边缘离纯白有多远；商品范围按「和背景色差多少」算，所以浅灰、彩色背景也能量占比。
    """
    small = img.copy()
    small.thumbnail((800, 800))
    width, height = small.size
    red, green, blue = small.split()
    darkest = ImageChops.darker(ImageChops.darker(red, green), blue)
    distance = ImageChops.invert(darkest)  # 0 = 纯白，数值越大离白色越远
    white = total = 0
    for box in _border_boxes(width, height):
        histogram = distance.crop(box).histogram()
        white += sum(histogram[:tolerance + 1])
        total += sum(histogram)
    border_white = white / float(total) if total else 0.0
    background = _background_color(small)
    diff = ImageChops.difference(small, Image.new("RGB", small.size, background))
    dr, dg, db = diff.split()
    strongest = ImageChops.lighter(ImageChops.lighter(dr, dg), db)  # 三个通道里差得最多的那个
    bbox = strongest.point(lambda v: 255 if v > product_threshold else 0).getbbox()
    if not bbox:
        return border_white, None, None, background
    x0, y0, x1, y1 = bbox
    fill_long = max((x1 - x0) / float(width), (y1 - y0) / float(height))
    area = (x1 - x0) * (y1 - y0) / float(width * height)
    return border_white, fill_long, area, background


def load(path):
    img = Image.open(path)
    fmt = img.format
    img = ImageOps.exif_transpose(img)
    has_alpha = False
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        has_alpha = rgba.split()[3].getextrema()[0] < 255  # 完全不透明的 RGBA 不算
    if has_alpha:
        canvas = Image.new("RGB", rgba.size, (255, 255, 255))
        canvas.paste(rgba, mask=rgba.split()[3])
        rgb = canvas
    else:
        rgb = img.convert("RGB")
    return rgb, fmt, has_alpha


def collect(paths, recursive):
    files = []
    for path in paths:
        if os.path.isdir(path):
            if recursive:
                for root, _, names in os.walk(path):
                    files += [os.path.join(root, n) for n in names
                              if n.lower().endswith(IMAGE_EXTS) and not n.startswith(".")]
            else:
                files += [os.path.join(path, n) for n in os.listdir(path)
                          if n.lower().endswith(IMAGE_EXTS) and not n.startswith(".")]
        elif os.path.isfile(path):
            files.append(path)
        else:
            usage_error("找不到：%s" % path)
    return sorted(set(files))


def audit(path, platform, is_main, check_white, tolerance):
    item = {"file": path, "main": is_main, "checks": []}
    try:
        img, fmt, has_alpha = load(path)
    except Exception as err:  # 打不开的文件直接记为不合格
        item["error"] = "打不开：%s" % err
        item["checks"].append({"level": FAIL, "rule": "文件可读", "detail": item["error"], "source": ""})
        return item
    width, height = img.size
    size_mb = os.path.getsize(path) / 1048576.0
    item.update({"width": width, "height": height, "ratio": ratio_label(width, height),
                 "format": fmt, "size_mb": round(size_mb, 2), "has_alpha": has_alpha})
    rules = PLATFORMS[platform]["rules"] if platform else []
    wants_pixels = check_white or (is_main and any(r[0] in ("main_white", "main_fill", "main_area") for r in rules))
    if wants_pixels:
        border_white, fill_long, area, background = analyse_pixels(img, tolerance)
        item.update({"border_white": round(border_white, 4),
                     "fill_long": None if fill_long is None else round(fill_long, 4),
                     "fill_area": None if area is None else round(area, 4), "background_rgb": list(background)})
        if fill_long is None:
            item["checks"].append({"level": WARN, "rule": "商品范围",
                                   "detail": "测不出商品范围（商品颜色和背景太接近），占比请人工确认", "source": ""})
        if check_white and not platform:
            level = INFO if border_white >= 0.98 else WARN
            item["checks"].append({"level": level, "rule": "白底",
                                   "detail": "边缘 %.1f%% 是纯白（容差 %d）" % (border_white * 100, tolerance),
                                   "source": ""})
            if fill_long is not None:
                item["checks"].append({"level": INFO, "rule": "占比",
                                       "detail": "商品长边占 %.0f%%，包围盒面积占 %.0f%%" % (fill_long * 100, area * 100),
                                       "source": ""})
    long_side, short_side = max(width, height), min(width, height)

    def add(level, rule, detail, source):
        item["checks"].append({"level": level, "rule": rule, "detail": detail, "source": source})

    for key, value, level, text, source in rules:
        if key == "ratio" and item["ratio"] not in value:
            add(level, text, "现在是 %s（%d×%d）" % (item["ratio"], width, height), source)
        elif key == "min_long" and long_side < value:
            add(level, text, "最长边 %dpx" % long_side, source)
        elif key == "zoom_long" and long_side < value:
            add(level, text, "最长边 %dpx" % long_side, source)
        elif key == "recommend_long" and long_side < value:
            add(WARN, text, "最长边 %dpx" % long_side, source)
        elif key == "max_long" and long_side > value:
            add(level, text, "最长边 %dpx" % long_side, source)
        elif key == "min_side" and short_side < value:
            add(level, text, "现在 %d×%d" % (width, height), source)
        elif key == "max_mb" and size_mb > value:
            add(level, text, "现在 %.1fMB" % size_mb, source)
        elif key == "formats" and fmt not in value:
            add(level, text, "现在是 %s" % fmt, source)
        elif key == "no_alpha" and has_alpha:
            # 主图透明会在部分平台显示成黑底，按不合格处理；副图只提醒
            add(FAIL if is_main else level, text, "这张有透明像素", source)
        elif key == "main_white" and is_main and item.get("border_white", 1) < value:
            add(level, text, "边缘只有 %.1f%% 是纯白（容差 %d）" % (item["border_white"] * 100, tolerance), source)
        elif key == "main_fill" and is_main and item.get("fill_long") is not None and item["fill_long"] < value:
            add(level, text, "商品长边只占 %.0f%%" % (item["fill_long"] * 100), source)
        elif key == "main_area" and is_main and item.get("fill_area") is not None and item["fill_area"] < value:
            add(level, text, "商品包围盒只占 %.0f%%" % (item["fill_area"] * 100), source)
    if check_white and platform and not is_main and item.get("border_white") is not None and item["border_white"] < 0.98:
        add(WARN, "白底", "边缘只有 %.1f%% 是纯白" % (item["border_white"] * 100), "")
    return item


def main(argv=None):
    parser = argparse.ArgumentParser(description="上架前图片机检（尺寸、比例、体积、格式、白底、占比）")
    parser.add_argument("paths", nargs="+", help="图片文件或文件夹")
    parser.add_argument("--platform", choices=sorted(PLATFORMS), help="按哪个平台的规则检查")
    parser.add_argument("--main", help="哪张是主图（文件名）；不填就用按文件名排序的第一张")
    parser.add_argument("--check-white", action="store_true", help="每张都检查白底和商品占比")
    parser.add_argument("--tolerance", type=int, default=3, help="纯白容差（0–255，默认 3）")
    parser.add_argument("--recursive", action="store_true", help="递归扫描子文件夹")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args(argv)
    if not 0 <= args.tolerance <= 255:
        usage_error("--tolerance 要在 0–255 之间")
    if args.main and not args.platform:
        usage_error("--main 要和 --platform 一起用（按平台规则检查主图）；只想看白底和占比用 --check-white")

    files = collect(args.paths, args.recursive)
    if not files:
        usage_error("没有找到图片（支持 %s）" % " ".join(IMAGE_EXTS))
    main_file = None
    if args.platform:
        if args.main:
            matches = [f for f in files if os.path.basename(f) == os.path.basename(args.main) or f == args.main]
            if not matches:
                usage_error("--main 指定的 %s 不在这批图片里" % args.main)
            main_file = matches[0]
        else:
            main_file = files[0]
    results = [audit(f, args.platform, f == main_file, args.check_white, args.tolerance) for f in files]

    batch_checks = []
    if args.platform:
        for key, value, level, text, source in PLATFORMS[args.platform]["rules"]:
            if key == "max_count" and len(files) > value:
                batch_checks.append({"level": level, "rule": text, "detail": "这批有 %d 张" % len(files),
                                     "source": source})
    failed = any(c["level"] == FAIL for r in results for c in r["checks"]) or \
        any(c["level"] == FAIL for c in batch_checks)

    if args.json:
        print(json.dumps({"platform": args.platform, "main": main_file, "images": results, "batch": batch_checks,
                          "notes": PLATFORMS[args.platform]["notes"] if args.platform else [],
                          "disclaimer": DISCLAIMER, "passed": not failed}, ensure_ascii=False, indent=2))
        return 1 if failed else 0

    if args.platform:
        print("按 %s 规则检查 %d 张图，主图：%s\n" % (PLATFORMS[args.platform]["name"], len(files),
                                              os.path.basename(main_file)))
    for item in results:
        if item.get("error"):
            print("✗ %s  %s" % (os.path.basename(item["file"]), item["error"]))
            continue
        extra = ""
        if item.get("border_white") is not None:
            fill = "测不出" if item.get("fill_long") is None else "%.0f%%" % (item["fill_long"] * 100)
            area = "测不出" if item.get("fill_area") is None else "%.0f%%" % (item["fill_area"] * 100)
            extra = "  白底边缘 %.1f%%  背景 RGB%s  商品长边 %s  包围盒面积 %s" % (
                item["border_white"] * 100, tuple(item["background_rgb"]), fill, area)
        marks = [c for c in item["checks"] if c["level"] in (FAIL, WARN)]
        head = "✗" if any(c["level"] == FAIL for c in marks) else ("⚠" if marks else "✓")
        print("%s %s%s  %d×%d %s  %.2fMB %s%s%s" % (
            head, os.path.basename(item["file"]), "（主图）" if item["main"] else "", item["width"], item["height"],
            item["ratio"], item["size_mb"], item["format"], "  带透明" if item["has_alpha"] else "", extra))
        for check in item["checks"]:
            symbol = {"fail": "✗", "warn": "⚠", "info": "·"}[check["level"]]
            source = "  [来源：%s]" % check["source"] if check["source"] else ""
            print("    %s %s：%s%s" % (symbol, check["rule"], check["detail"], source))
    for check in batch_checks:
        print("✗ 整批：%s：%s  [来源：%s]" % (check["rule"], check["detail"], check["source"]))
    if args.platform:
        for note in PLATFORMS[args.platform]["notes"]:
            print("\n提醒：" + note)
    print("\n" + DISCLAIMER)
    print("结果：%s" % ("有不合格项（✗）" if failed else "机检未发现硬伤"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
