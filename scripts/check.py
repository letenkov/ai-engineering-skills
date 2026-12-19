"""Validate the repository's restricted frontmatter format and score CLI."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "skills/llm-evaluation/scripts/score.py"


class Checks(unittest.TestCase):
    def test_catalog(self):
        catalog = (ROOT / "README.md").read_text(encoding="utf-8")
        names = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
        self.assertTrue(names)
        self.assertEqual(names, set(re.findall(r"\(skills/([^/]+)/SKILL.md\)", catalog)))
        rows = re.findall(r"^\| \[([^]]+)\]\(skills/([^/]+)/SKILL\.md\)", catalog, re.M)
        self.assertCountEqual(rows, [(name, name) for name in names])
        descriptions = set()
        for name in sorted(names):
            with self.subTest(name=name):
                self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLess(len(name), 64)
                data = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                start, title, description, end, body = data.split("\n", 4)
                self.assertEqual((start, title, end), ("---", "name: " + name, "---"))
                self.assertTrue(description.startswith("description: "))
                desc = json.loads(description[len("description: "):])
                self.assertTrue(desc.strip() and body.strip())
                self.assertNotIn(desc, descriptions)
                descriptions.add(desc)
                instructions, heading, example = body.partition("## Контрольный пример\n")
                self.assertRegex(instructions, r"(?m)^1\. [А-Яа-яЁё]")
                self.assertTrue(heading and example.strip())
                self.assertNotRegex(example, r"(?m)^## ")
        print(f"Validated {len(names)} skills")

    def test_docs(self):
        names = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        for path in ROOT.rglob("*.md"):
            doc = path.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)]+)\)", doc):
                if link.startswith(("https://", "http://", "#")):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(),
                                f"{path}: broken link {link}")
        cases = (ROOT / "examples/cases.md").read_text(encoding="utf-8")
        prompts = re.findall(r"```text\n(.*?)\n```", cases, re.S)
        self.assertTrue(prompts)
        self.assertEqual(set(re.findall(r"\$([a-z][a-z0-9-]*)", "\n".join(prompts))), names)
        template = (ROOT / "templates/AGENTS.example.md").read_text(encoding="utf-8")
        self.assertCountEqual(re.findall(r"\$([a-z][a-z0-9-]*)", template), names)

    def test_case_ids_and_prompts(self):
        cases = (ROOT / "examples/cases.md").read_text(encoding="utf-8")
        ids = set()
        for section in re.split(r"^### ", cases, flags=re.M)[1:]:
            case_id = section.split()[0]
            self.assertRegex(case_id, r"^[A-Z]+-[0-9]+$")
            self.assertNotIn(case_id, ids)
            ids.add(case_id)
            self.assertRegex(section, r"```text\n\$[a-z][a-z0-9-]*\b", case_id)
        self.assertTrue(ids)

    def run_score(self, gold, predictions, code=0):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a.json", Path(tmp) / "b.json"
            a.write_text(gold, encoding="utf-8")
            b.write_text(predictions, encoding="utf-8")
            result = subprocess.run([sys.executable, CLI, a, b], capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stderr)
            if code == 0:
                return json.loads(result.stdout)

    def test_example(self):
        ex = ROOT / "examples"
        result = self.run_score((ex / "gold.json").read_text(), (ex / "predicted.json").read_text())
        self.assertEqual(result, dict(total=3, correct=1, answered=2, accuracy=1/3,
                                      coverage=2/3, wrong=["decision-1"], missing=["decision-2"]))

    def test_limits(self):
        gold = '{"x":"yes"}'
        self.assertEqual(self.run_score(gold, gold)["accuracy"], 1)
        self.assertEqual(self.run_score(gold, "{}")["accuracy"], 0)

    def test_invalid_inputs(self):
        for bad in ['{"y":"yes"}', '{"x":"a","x":"b"}', '{"x":null}', '[]', '{', '{"x":" "}']:
            with self.subTest(bad=bad):
                self.run_score('{"x":"yes"}', bad, 2)
        self.run_score('{}', '{}', 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
