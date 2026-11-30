#!/usr/bin/env python3
"""把仓库根目录 scripts/ 下的脚本、LICENSE 和 THIRD_PARTY_NOTICES.md 同步到各 skill 目录。

每个 skill 都要能单独复制使用，所以脚本是复制而不是引用。
修改 scripts/ 后运行：python3 tools/sync_scripts.py
检查是否同步（CI 用）：python3 tools/sync_scripts.py --check
"""
import argparse
import filecmp
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
SKILLS = os.path.join(ROOT, "skills")

LEGAL_FILES = ["LICENSE", "THIRD_PARTY_NOTICES.md"]

ASSEMBLE = ["assemble.py", "make_subs.py", "make_bgm.py", "tts_edge.py", "make_cards.py", "preview.py"]

SKILL_SCRIPTS = {
    "jiguang-ai": ["jiguang.py"],
    # 视频
    "jiguang-viral-breakdown": ["jiguang.py"],
    "jiguang-viral-remake": ["jiguang.py"],
    "jiguang-hook-3s-script": ["jiguang.py"],
    "jiguang-selling-point-storyboard": ["jiguang.py"],
    "jiguang-image-to-video": ["jiguang.py"],
    "jiguang-video-assemble": ["jiguang.py"] + ASSEMBLE,
    "jiguang-platform-export": ["jiguang.py", "export_platform.py", "cover_ab.py"],
    "jiguang-benchmark-accounts": ["jiguang.py"],
    "jiguang-ugc-video-ad": ["jiguang.py"],
    "jiguang-video-prompt-craft": ["jiguang.py"],
    "jiguang-live-commerce": ["jiguang.py", "live_clip.py"],
    # 图片
    "jiguang-white-bg-main-image": ["jiguang.py", "check_main_image.py"],
    "jiguang-main-image-set": ["jiguang.py", "check_main_image.py"],
    "jiguang-lifestyle-scene": ["jiguang.py"],
    "jiguang-model-try-on": ["jiguang.py", "make_grid.py"],
    "jiguang-detail-page": ["jiguang.py", "stitch_long_image.py", "crop_to_modules.py"],
    "jiguang-promo-poster": ["jiguang.py", "crop_to_modules.py"],
    "jiguang-batch-image-edit": ["jiguang.py", "check_main_image.py"],
    "jiguang-competitor-main-image": ["jiguang.py"],
    "jiguang-listing-qa": ["jiguang.py", "audit_images.py", "check_main_image.py"],
    "jiguang-brand-visual-system": ["jiguang.py"],
    "jiguang-ad-creative-test": ["jiguang.py", "make_grid.py"],
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="只检查，不复制；有差异时退出码 1")
    args = parser.parse_args()
    problems = []
    present = sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))
    for name in present:
        if name not in SKILL_SCRIPTS:
            problems.append("skills/%s 没有在 SKILL_SCRIPTS 里登记" % name)
    for name in SKILL_SCRIPTS:
        if name not in present:
            problems.append("SKILL_SCRIPTS 里的 %s 没有对应的 skills/%s/SKILL.md" % (name, name))
    for name, files in SKILL_SCRIPTS.items():
        if name not in present:
            continue
        target_dir = os.path.join(SKILLS, name, "scripts")
        expected = set(files)
        if os.path.isdir(target_dir):
            for extra in sorted(set(os.listdir(target_dir)) - expected):
                if extra == "__pycache__":
                    continue
                if args.check:
                    problems.append("skills/%s/scripts/%s 不在登记清单里" % (name, extra))
                else:
                    path = os.path.join(target_dir, extra)
                    if os.path.isfile(path):
                        os.remove(path)
        for file_name in files:
            source = os.path.join(SCRIPTS, file_name)
            target = os.path.join(target_dir, file_name)
            if not os.path.isfile(source):
                problems.append("scripts/%s 不存在" % file_name)
                continue
            if os.path.isfile(target) and filecmp.cmp(source, target, shallow=False):
                continue
            if args.check:
                problems.append("skills/%s/scripts/%s 没同步" % (name, file_name))
            else:
                os.makedirs(target_dir, exist_ok=True)
                shutil.copy2(source, target)
                print("同步 %s → skills/%s/scripts/" % (file_name, name))
    # 按 skill 单独安装时也要带上许可证和第三方声明（MIT 要求随副本分发）
    for name in present:
        for file_name in LEGAL_FILES:
            source = os.path.join(ROOT, file_name)
            target = os.path.join(SKILLS, name, file_name)
            if os.path.isfile(target) and filecmp.cmp(source, target, shallow=False):
                continue
            if args.check:
                problems.append("skills/%s/%s 没同步" % (name, file_name))
            else:
                shutil.copy2(source, target)
                print("同步 %s → skills/%s/" % (file_name, name))
    for problem in problems:
        print("✗ " + problem, file=sys.stderr)
    if problems:
        return 1
    print("全部同步" if args.check else "完成")
    return 0


if __name__ == "__main__":
    sys.exit(main())
