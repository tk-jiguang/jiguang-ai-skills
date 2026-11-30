"""检查每个 skill 的格式，以及 SKILL.md 里写的命令真的能跑。

运行：python3 -m unittest discover -s tests -v
"""
import json
import os
import re
import shlex
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILLS = os.path.join(ROOT, "skills")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import jiguang  # noqa: E402
import sync_scripts  # noqa: E402

PROMO = ["gptimage2.asia", "tryallapi", "omnimaas", "cloubic", "dlazy", "maynor1024", "claude-opus.top",
         "apiz.ai", "wzyp.cn", "higgsfield", "muapi"]


ATTRIBUTION_NAMES = ["dlazy-ai/ecommerce-skills", "dlazy-ai", "copyright (c) 2026 dlazy"]


def skill_dirs():
    return sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip().strip('"')
    return fields


def command_lines(text):
    """取出 SKILL.md 里所有 `python3 scripts/jiguang.py ...` 命令（合并反斜杠续行）。"""
    joined = re.sub(r"\\\n\s*", " ", text)
    for line in joined.splitlines():
        for match in re.finditer(r"python3 scripts/jiguang\.py([^`|\n]*)", line):
            yield match.group(1).strip()


def subparser_flags():
    parser = jiguang.build_parser()
    action = next(a for a in parser._actions if a.__class__.__name__ == "_SubParsersAction")
    result = {}
    for name, sub in action.choices.items():
        flags = set()
        for act in sub._actions:
            flags.update(act.option_strings)
        result[name] = flags
    return result


class SkillFormat(unittest.TestCase):
    def test_every_skill_has_valid_frontmatter(self):
        names = skill_dirs()
        self.assertGreaterEqual(len(names), 15)
        for name in names:
            meta = frontmatter(read(os.path.join(SKILLS, name, "SKILL.md")))
            self.assertIsNotNone(meta, "%s 缺少 frontmatter" % name)
            self.assertEqual(meta.get("name"), name, "%s 的 name 和目录名不一致" % name)
            self.assertRegex(name, r"^jiguang-[a-z0-9-]+$")
            self.assertLessEqual(len(name), 64)
            description = meta.get("description", "")
            self.assertTrue(description, "%s 缺少 description" % name)
            self.assertLessEqual(len(description), 1024, "%s 的 description 超过 1024 字符" % name)
            self.assertIn("Use when", description, "%s 的 description 要写触发词" % name)

    def test_scripts_referenced_are_bundled(self):
        for name in skill_dirs():
            text = read(os.path.join(SKILLS, name, "SKILL.md"))
            bundled = set(sync_scripts.SKILL_SCRIPTS.get(name, []))
            for script in set(re.findall(r"python3 scripts/([a-z_]+\.py)", text)):
                self.assertIn(script, bundled, "%s 引用了 scripts/%s 但没登记同步" % (name, script))

    def test_cli_commands_in_docs_are_valid(self):
        flags = subparser_flags()
        checked = 0
        for name in skill_dirs():
            for folder, _, files in os.walk(os.path.join(SKILLS, name)):
                if os.sep + "scripts" in folder:
                    continue
                for file_name in files:
                    if not file_name.endswith(".md"):
                        continue
                    text = read(os.path.join(folder, file_name))
                    for command in command_lines(text):
                        try:
                            tokens = shlex.split(command)
                        except ValueError:
                            tokens = command.split()
                        tokens = [t for t in tokens if t not in ("--json",)]
                        if not tokens or tokens[0].startswith("<"):
                            continue
                        sub = tokens[0]
                        where = "%s/%s: python3 scripts/jiguang.py %s" % (name, file_name, command)
                        self.assertIn(sub, flags, "未知子命令 " + where)
                        for token in tokens[1:]:
                            if token.startswith("--"):
                                flag = token.split("=", 1)[0]
                                self.assertIn(flag, flags[sub], "子命令 %s 没有参数 %s：%s" % (sub, flag, where))
                        checked += 1
        self.assertGreater(checked, 20)

    def test_scripts_synced(self):
        proc = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "sync_scripts.py"), "--check"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_no_third_party_promotion_or_secrets(self):
        for folder, _, files in os.walk(ROOT):
            if any(part in folder for part in (".git", "__pycache__", os.sep + "tests")):
                continue
            for file_name in files:
                if not file_name.endswith((".md", ".py", ".json")):
                    continue
                path = os.path.join(folder, file_name)
                text = read(path)
                lowered = text.lower()
                rel = os.path.relpath(path, ROOT)
                if os.path.basename(rel) != "THIRD_PARTY_NOTICES.md":
                    # 署名里必须写出来源仓库名，这些不算推广
                    for allowed in ATTRIBUTION_NAMES:
                        lowered = lowered.replace(allowed, "")
                    for word in PROMO:
                        self.assertNotIn(word, lowered, "%s 里出现第三方推广 %s" % (rel, word))
                self.assertIsNone(re.search(r"jg_live_[A-Za-z0-9]{8,}", text), "%s 里像是有真实 Key" % rel)

    def test_marketplace_lists_every_skill(self):
        data = json.loads(read(os.path.join(ROOT, ".claude-plugin", "marketplace.json")))
        listed = set()
        for plugin in data["plugins"]:
            listed.update(os.path.basename(p.rstrip("/")) for p in plugin["skills"])
        self.assertEqual(listed, set(skill_dirs()))


if __name__ == "__main__":
    unittest.main()
