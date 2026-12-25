"""Checks on the skills themselves: format, links, shared rules and credits."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = sorted(p.parent for p in ROOT.glob("skills/*/SKILL.md"))
TEXT = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.relative_to(ROOT).parts and p.suffix in {".md", ".py", ".json", ".yml", ".csv"}]


def section(text, title):
    return re.search(rf"^## {title}\n(.*?)(?=^## |\Z)", text, re.S | re.M).group(1).strip()


class Skills(unittest.TestCase):
    def test_there_are_six_and_the_readme_lists_them(self):
        readme = (ROOT / "README.md").read_text()
        self.assertEqual(len(SKILLS), 6)
        for skill in SKILLS:
            self.assertIn(f"skills/{skill.name}/SKILL.md", readme)

    def test_names_and_descriptions(self):
        for skill in SKILLS:
            head = re.match(r"---\n(.*?)\n---\n", (skill / "SKILL.md").read_text(), re.S).group(1)
            description = re.search(r"description: >-\n  (.+)", head).group(1)
            with self.subTest(skill.name):
                self.assertIn(f"name: {skill.name}\n", head)
                self.assertLessEqual(len(description), 1024)
                self.assertIn("Use when", description)
                self.assertIn("Not for", description)

    def test_ground_rules_are_the_same_everywhere(self):
        self.assertEqual(len({section((s / "SKILL.md").read_text(), "Ground rules") for s in SKILLS}), 1)

    def test_each_skill_works_alone(self):
        for skill in SKILLS:
            text = (skill / "SKILL.md").read_text()
            self.assertNotIn("](../", text, skill.name)
            for path in re.findall(r"(?:assets|references|scripts)/[\w.-]+\.\w+", text):
                self.assertTrue((skill / path).is_file(), f"{skill.name}: {path}")
            used = set(re.findall(r"(?:assets|references|scripts)/[\w.-]+\.\w+", text))
            files = {str(p.relative_to(skill)) for p in skill.rglob("*") if p.is_file() and p.name != "SKILL.md" and "__pycache__" not in p.parts}
            self.assertEqual(files - used, set(), f"{skill.name} never mentions these files")


class Repo(unittest.TestCase):
    def test_local_links_work(self):
        for page in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)#\s]+)", page.read_text()):
                if not target.startswith(("http", "mailto")):
                    self.assertTrue((page.parent / target).exists(), f"{page.relative_to(ROOT)} -> {target}")

    def test_versions_and_names_agree(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])

    def test_third_party_credits_name_a_commit_and_a_real_file(self):
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text().split("# Licence texts")[0]
        self.assertEqual(len(re.findall(r"commit `[0-9a-f]{40}`", notices)), 5)
        for path in re.findall(r"`(skills/[^`]+)`", notices):
            if not path.startswith("skills/process"):
                self.assertTrue((ROOT / path).exists(), path)

    def test_no_dashes_credentials_or_home_folders(self):
        bad = re.compile("/Users/|/private/tmp|sk-[A-Za-z0-9]{20}|gh[pousr]_[A-Za-z0-9]{20}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY")
        for page in TEXT:
            if page.name not in {"THIRD_PARTY_NOTICES.md", "test_repo.py"}:
                self.assertIsNone(bad.search(page.read_text()), page.relative_to(ROOT))
                if "examples" not in page.parts:  # example results stay exactly as AI wrote them
                    self.assertIsNone(re.search("[\u2013\u2014]", page.read_text()), page.relative_to(ROOT))


if __name__ == "__main__":
    unittest.main()
