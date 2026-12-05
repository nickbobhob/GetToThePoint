import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "get-to-the-point"
SKILL_MD = SKILL / "SKILL.md"
RULES = SKILL / "references" / "rules.md"
VOICE = SKILL / "references" / "voice.md"
FORMATS = SKILL / "references" / "formats"
sys.path.insert(0, str(SKILL / "scripts"))

from check_brevity import check, load_thresholds  # noqa: E402

T = load_thresholds(RULES)
RULE_ID = re.compile(r"\bSB(?:-[A-Z0-9]+)+")
FENCE = re.compile(r"^```(before|example)([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)
SKIP_PARTS = {"__pycache__", ".DS_Store"}
# Eval inputs that contain em dashes on purpose, to check that the skill removes them.
DASH_TEST_INPUTS = {"evals/project-update-rambling/files/status-email.txt"}


def frontmatter(text):
    """Parse the simple one-line `key: value` frontmatter of SKILL.md (stdlib only)."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(": ")
        if sep:
            out[key.strip()] = value.strip()
    return out


def fenced_blocks(text):
    """Yield (kind, flags, body) for each ```before and ```example block, in order."""
    for m in FENCE.finditer(text):
        yield m.group(1), m.group(2).split(), m.group(3)


class SkillMd(unittest.TestCase):
    def test_frontmatter_name_and_description(self):
        fm = frontmatter(SKILL_MD.read_text(encoding="utf-8"))
        self.assertIsNotNone(fm, "SKILL.md has no frontmatter")
        self.assertEqual(fm.get("name"), "get-to-the-point")
        self.assertEqual(SKILL.name, fm.get("name"))
        desc = fm.get("description", "")
        self.assertTrue(50 < len(desc) <= 1024, len(desc))
        # A one-line plain YAML scalar: these would break parsing or the validator.
        for bad in (": ", " #", "<", ">"):
            self.assertNotIn(bad, desc)
        self.assertNotIn(desc[0], "\"'[{&*!|>%@`")

    def test_skill_md_under_200_lines(self):
        n = len(SKILL_MD.read_text(encoding="utf-8").splitlines())
        self.assertLess(n, 200)

    def test_skill_md_points_to_voice_and_rules(self):
        text = SKILL_MD.read_text(encoding="utf-8")
        for path in ("references/voice.md", "references/rules.md",
                     "references/formats/", "scripts/check_brevity.py"):
            self.assertIn(path, text)
        for flag in ("--format", "=== SOURCE ===", "--plain"):
            self.assertIn(flag, text)


class RuleIds(unittest.TestCase):
    def test_every_cited_rule_id_exists(self):
        defined = set(re.findall(r"^### (GTP(?:-[A-Z0-9]+)+)\s*$",
                                 RULES.read_text(encoding="utf-8"), re.M))
        self.assertGreater(len(defined), 60)
        files = [SKILL_MD, VOICE, *sorted(FORMATS.glob("*.md"))]
        self.assertGreater(len(files), 2)
        for f in files:
            for rid in RULE_ID.findall(f.read_text(encoding="utf-8")):
                self.assertIn(rid, defined, f"{f.name} cites unknown rule {rid}")


class Formats(unittest.TestCase):
    def test_every_v1_format_has_reference(self):
        self.assertEqual(set(T["v1_formats"]), {f.stem for f in FORMATS.glob("*.md")})

    def test_examples_are_clean(self):
        for fmt in T["v1_formats"]:
            path = FORMATS / f"{fmt}.md"
            source = None
            examples = 0
            for kind, flags, body in fenced_blocks(path.read_text(encoding="utf-8")):
                if kind == "before":
                    source = body
                    continue
                examples += 1
                self.assertIsNotNone(source, f"{fmt}: example without a before block")
                findings = check(body, T, fmt=fmt, plain="plain" in flags, source=source)
                bad = [f for f in findings if f.severity in ("error", "warn")]
                self.assertEqual(bad, [], f"{fmt} example {examples}")
            self.assertGreaterEqual(examples, 1, f"{fmt}: no ```example block")


class Dashes(unittest.TestCase):
    def test_no_dashes_anywhere_in_skill(self):
        checked = 0
        for f in SKILL.rglob("*"):
            if not f.is_file() or SKIP_PARTS & set(f.parts) or f.suffix == ".pyc":
                continue
            if f.relative_to(SKILL).as_posix() in DASH_TEST_INPUTS:
                continue
            text = f.read_text(encoding="utf-8")
            checked += 1
            for ch in ("\u2013", "\u2014"):
                self.assertNotIn(ch, text, f"dash U+{ord(ch):04X} in {f.relative_to(ROOT)}")
        self.assertGreater(checked, 2)


if __name__ == "__main__":
    unittest.main()
