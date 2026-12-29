import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills/secure-design-system/scripts/audit.py"


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path), "--json"], capture_output=True, text=True)


def rules(source, name="A.jsx"):
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, name).write_text(source, encoding="utf-8")
        return {f["rule"] for f in json.loads(run(folder).stdout)["findings"]}


class AuditTest(unittest.TestCase):
    def test_before_has_findings_and_after_is_clean(self):
        before = {f["rule"] for f in json.loads(run(ROOT / "examples/before").stdout)["findings"]}
        self.assertEqual(before, {"vague-question", "vague-button", "swallowed-error"})
        self.assertEqual(json.loads(run(ROOT / "examples/after").stdout)["findings"], [])

    def test_risky_action(self):
        self.assertIn("risky-action", rules("<button>Delete account</button>"))
        self.assertNotIn("risky-action", rules("<button>Delete</button><button>Undo</button>"))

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


if __name__ == "__main__":
    unittest.main()
