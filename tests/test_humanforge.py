import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from humanforge import catalog
from humanforge.detector import audit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def test_ai_example_scores_low():
    report = audit(read("examples/ai-look.html"))
    assert report.score < 35, report.score
    rules = {f.rule for f in report.findings}
    assert "purple-blue-gradient" in rules
    assert "emoji-icons" in rules
    assert "generic-ai-copy" in rules


def test_human_example_scores_high():
    report = audit(read("examples/human.html"))
    assert report.score >= 85, [(f.rule, f.penalty) for f in report.findings]


def test_empty_page_no_crash():
    report = audit("<html><body>hello</body></html>")
    assert 0 <= report.score <= 100


def test_report_json_shape():
    data = audit(read("examples/ai-look.html")).to_dict()
    json.dumps(data)
    assert data["grade"] in "ABCDF"
    assert all(f["fix"] for f in data["findings"])


def test_catalog_counts():
    assert len(catalog.directions()) >= 40
    assert len(catalog.palettes()) >= 60
    assert len(catalog.fonts()) >= 40


def test_catalog_filter_and_recipe():
    assert catalog.directions("fintech")
    assert catalog.palettes("dark")
    assert catalog.find_direction("editorial")["name"] == "Editorial Broadsheet"
    assert catalog.find_direction("no-such-thing") is None


def test_every_direction_complete():
    for d in catalog.directions():
        assert all(d[k] for k in
                   ["name", "tags", "when", "layout", "type", "motion", "avoid"])


def test_cli_audit_exit_codes():
    ok = subprocess.run([sys.executable, "-m", "humanforge", "audit",
                         "examples/human.html", "--min-score", "70"],
                        cwd=ROOT, capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    bad = subprocess.run([sys.executable, "-m", "humanforge", "audit",
                          "examples/ai-look.html", "--min-score", "70"],
                         cwd=ROOT, capture_output=True, text=True)
    assert bad.returncode == 1
    assert "Human score" in bad.stdout


def test_cli_catalog_commands():
    for cmd in [["directions"], ["palettes", "--mood", "dark"],
                ["fonts"], ["checklist"], ["recipe", "swiss"]]:
        res = subprocess.run([sys.executable, "-m", "humanforge", *cmd],
                             cwd=ROOT, capture_output=True, text=True)
        assert res.returncode == 0, (cmd, res.stderr)
        assert res.stdout.strip()


# --- unittest discovery ---------------------------------------------------
# CI may run `python -m unittest discover -s tests`, which only collects
# unittest.TestCase subclasses — the plain test_* functions above are
# pytest-style and were silently undiscovered (0 tests ran). Wrap each
# function so both runners execute the same checks.
import unittest


class HumanForgeTests(unittest.TestCase):
    def test_ai_example_scores_low(self):
        test_ai_example_scores_low()

    def test_human_example_scores_high(self):
        test_human_example_scores_high()

    def test_empty_page_no_crash(self):
        test_empty_page_no_crash()

    def test_report_json_shape(self):
        test_report_json_shape()

    def test_catalog_counts(self):
        test_catalog_counts()

    def test_catalog_filter_and_recipe(self):
        test_catalog_filter_and_recipe()

    def test_every_direction_complete(self):
        test_every_direction_complete()

    def test_cli_audit_exit_codes(self):
        test_cli_audit_exit_codes()

    def test_cli_catalog_commands(self):
        test_cli_catalog_commands()


if __name__ == "__main__":
    unittest.main()
