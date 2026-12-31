import html
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills/secure-design-system/scripts/audit.py"


def run(path, *options):
    return subprocess.run([sys.executable, str(SCRIPT), str(path), "--json", *options], capture_output=True, encoding="utf-8")


def rules(source, name="A.jsx", *options):
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, name).write_text(source, encoding="utf-8")
        return {f["rule"] for f in json.loads(run(folder, *options).stdout)["findings"]}


class AuditTest(unittest.TestCase):
    def test_before_has_findings_and_after_is_clean(self):
        before = {f["rule"] for f in json.loads(run(ROOT / "examples/before").stdout)["findings"]}
        self.assertEqual(before, {"vague-question", "vague-button", "swallowed-error"})
        self.assertEqual(json.loads(run(ROOT / "examples/after").stdout)["findings"], [])

    def test_risky_action(self):
        self.assertIn("risky-action", rules("<button>Delete account</button>"))
        self.assertNotIn("risky-action", rules("<button>Delete</button><button>Undo</button>"))

    def test_send_money_button(self):
        self.assertIn("risky-action", rules("<button>Send $900</button>"))

    def test_words_from_another_industry(self):
        button = "<button>Prescribe 10 mg</button><button>Shut down pump</button>"
        self.assertNotIn("risky-action", rules(button))
        self.assertIn("risky-action", rules(button, "A.jsx", "--also", "prescribe"))
        self.assertIn("risky-action", rules(button, "A.jsx", "--also", "evict, shut down"))

    def test_load_without_failed_state(self):
        self.assertIn("no-failed-state", rules("fetch('/alerts').then(show)"))
        self.assertNotIn("no-failed-state", rules("const { isError } = useQuery(q)"))

    def test_paste_and_raw_html(self):
        self.assertIn("blocks-paste", rules("<input onPaste={(e) => e.preventDefault()} />"))
        self.assertIn("raw-html", rules('<p v-html="note"></p>', "A.vue"))

    def test_nothing_read_is_not_a_pass(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(run(folder).returncode, 2)
        self.assertEqual(run("/no/such/path").returncode, 2)

    def test_skips_dependencies(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "node_modules").mkdir()
            Path(folder, "node_modules/x.js").write_text("confirm('Are you sure')")
            Path(folder, "ok.jsx").write_text("<p>Hi</p>")
            self.assertEqual(json.loads(run(folder).stdout)["findings"], [])

    def prompt(self):
        found = re.findall(r"```text\n(.*?)```", (ROOT / "PROMPT.md").read_text(encoding="utf-8"), re.S)
        self.assertEqual(len(found), 1)
        return found[0]

    def test_prompt_covers_the_whole_skill(self):
        prompt = self.prompt()
        for name in ("Action", "Setting", "Status", "Decision card", "Receipt", "Go", "Glance", "Stop"):
            self.assertIn(f"- {name}:", prompt)
        self.assertIn("https://github.com/rockysahooart/secure-design-system", prompt)

    def test_both_pages_show_the_same_prompt(self):
        for page in ("docs/index.html", "docs/start/index.html"):
            text = (ROOT / page).read_text(encoding="utf-8")
            shown = re.search(r'<textarea id="prompt"[^>]*>(.*?)</textarea>', text, re.S).group(1)
            self.assertEqual(html.unescape(shown), self.prompt(), page)

    def test_prompt_asks_for_the_format_the_review_sheet_reads(self):
        prompt = self.prompt()
        page = (ROOT / "docs/review/index.html").read_text(encoding="utf-8")
        self.assertIn("CHANGE 1:", prompt)
        for field in ("Speed", "Now", "After", "Why", "Protects", "Keep"):
            self.assertRegex(prompt, rf"(?m)^{field}: ")
            self.assertIn(f"\\n{field}: ", page)

    def test_links_between_files_work(self):
        for page in [*ROOT.glob("*.md"), *ROOT.glob("skills/**/*.md")]:
            for link in re.findall(r"\]\((?!http|#)([^)#]+)", page.read_text(encoding="utf-8")):
                self.assertTrue((page.parent / link).exists(), f"{page.name}: {link}")

    def test_every_guide_the_skill_names_exists(self):
        skill = ROOT / "skills/secure-design-system"
        named = re.findall(r"`((?:references|assets|scripts)/[\w./-]+)`", (skill / "SKILL.md").read_text(encoding="utf-8"))
        self.assertTrue(named)
        for name in named:
            self.assertTrue((skill / name).exists(), name)


if __name__ == "__main__":
    unittest.main()
