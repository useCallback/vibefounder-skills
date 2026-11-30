import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta

PACK = pathlib.Path(__file__).resolve().parents[1] / "calculators"


def load(skill, name):
    spec = importlib.util.spec_from_file_location(name, PACK / skill / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ls = load("planning-launches", "launch_slope")
pc = load("reviewing-landing-pages", "page_check")
si = load("inviting-beta-users", "score_invites")
sf = load("auditing-signup", "signup_funnel")
ct = load("finding-build-bottlenecks", "cycle_time")
og = load("finding-underserved-outcomes", "outcome_gap")
sl = load("linting-surveys", "survey_lint")
er = load("building-ai-evals", "eval_report")
ro = load("ranking-automation-work", "rank_operations")


class LaunchSlope(unittest.TestCase):
    def test_spike_is_skipped(self):
        d = date(2026, 3, 1)
        vals = [1, 2, 3, 500, 400, 10, 13, 16]  # +1/day, spike on days 3-4, then +3/day
        rows = [(d + timedelta(days=i), v) for i, v in enumerate(vals)]
        r = ls.analyze(rows, date(2026, 3, 4), skip=2)
        self.assertEqual((r["n_before"], r["n_after"]), (3, 3))
        self.assertAlmostEqual(r["slope_before"], 1)
        self.assertAlmostEqual(r["slope_after"], 3)
        self.assertAlmostEqual(r["change"], 2)
        self.assertTrue(r["thin"])

    def test_missing_days_use_calendar(self):
        self.assertAlmostEqual(ls.slope([(date(2026, 1, 1), 0), (date(2026, 1, 11), 20)]), 2)

    def test_one_side_empty(self):
        with self.assertRaises(ValueError):
            ls.analyze([(date(2026, 1, 1), 1)], date(2026, 1, 1))


class PageCheck(unittest.TestCase):
    def test_contrast(self):  # WCAG: black on white is 21:1; #767676 on white is the known 4.54
        self.assertAlmostEqual(pc.contrast("#000", "#ffffff"), 21)
        self.assertAlmostEqual(pc.contrast("#767676", "#ffffff"), 4.54, places=2)
        self.assertEqual(pc.contrast("#123456", "#fff"), pc.contrast("#fff", "#123456"))
        with self.assertRaises(ValueError):
            pc.contrast("red", "#fff")

    def test_extract(self):
        r = pc.check("<h1>Ship <b>fast</b></h1><script>var x='Sign up'</script><h2>Why</h2>"
                     "<a href=#>Sign up</a><a href=#>Sign Up</a><a>sign up</a><a>About</a><button>Go</button>")
        self.assertEqual(r["headings"], [("h1", "Ship fast"), ("h2", "Why")])
        self.assertEqual(r["actions"], {"sign up": 3, "go": 1})
        self.assertEqual((r["repeated"], r["bold"], r["h1_count"]), (["sign up"], ["fast"], 1))


class Invites(unittest.TestCase):
    def test_rank(self):
        rows = [{"id": "a", "fit": "5", "pain": "2", "effort": "3"}, {"id": "b", "fit": "4", "pain": "4", "effort": "4"},
                {"id": "c", "fit": "5", "pain": "5", "effort": "0"}]
        self.assertEqual(si.rank(rows), [("b", 64), ("a", 30), ("c", 0)])

    def test_bad(self):
        for fit in ("", "6", "nan"):
            with self.assertRaises(ValueError):
                si.rank([{"id": "a", "fit": fit, "pain": "1", "effort": "1"}])


class Signup(unittest.TestCase):
    def test_rates(self):
        r = sf.analyze([("mobile", 100, 60), ("desktop", 100, 90), ("tablet", 10, 7)])
        self.assertEqual([x["below_alert"] for x in r], [True, False, False, False])  # 157/210 = 74.8%
        self.assertTrue(r[2]["thin"])  # exactly 70% is not below
        self.assertEqual((r[3]["started"], r[3]["completed"]), (210, 157))

    def test_impossible_and_zero(self):
        with self.assertRaises(ValueError):
            sf.analyze([("x", 1, 2)])
        self.assertIsNone(sf.analyze([("x", 0, 0)])[0]["rate"])


class Cycle(unittest.TestCase):
    H = ["item", "pain", "built", "reviewed"]

    def test_totals(self):
        r, gaps = ct.analyze(self.H, [["A", "2026-01-01", "2026-01-03", "2026-01-13"], ["B", "2026-01-01", "2026-01-05", ""]])
        self.assertEqual((r[0]["stage"], r[0]["total"], r[0]["n"]), ("built -> reviewed", 10, 1))
        self.assertEqual((r[1]["total"], r[1]["median"], r[1]["longest"]), (6, 3, (4, "B")))
        self.assertEqual(gaps, 1)

    def test_backwards(self):
        with self.assertRaises(ValueError):
            ct.analyze(self.H, [["A", "2026-01-03", "", "2026-01-01"]])


class Gap(unittest.TestCase):
    @staticmethod
    def row(r, s, i, sat, o="find"):
        return {"respondent": r, "segment": s, "outcome": o, "importance": i, "satisfaction": sat}

    def test_gap_and_weak_last(self):
        rows = [self.row(str(k), "big", "5", "2") for k in range(5)] + [self.row("z", "small", "5", "1"), self.row("y", "small", "", "1")]
        r, skipped = og.analyze(rows)
        self.assertEqual((r[0]["segment"], r[0]["gap"], r[0]["weak"]), ("big", 3, False))
        self.assertTrue(r[1]["weak"])  # larger gap (4) but n=1
        self.assertEqual(skipped, 1)

    def test_bad(self):
        with self.assertRaises(ValueError):
            og.analyze([self.row("a", "s", "6", "1")])
        with self.assertRaises(ValueError):
            og.analyze([self.row("a", "s", "4", "1")] * 2)


class Lint(unittest.TestCase):
    def codes(self, *qs):
        return {c for _, c, _ in sl.lint({"questions": list(qs)})}

    def test_flags(self):
        self.assertEqual(self.codes({"text": "How often is setup fast and easy?", "options": ["1-5", "5-10"]}),
                         {"vague", "double", "no-exit", "overlap"})
        self.assertIn("agree", self.codes({"text": "Setup is easy", "type": "scale", "options": ["Strongly agree", "Disagree"]}))
        self.assertIn("open-order", self.codes({"text": "Why?", "type": "open"}, {"text": "Size?", "type": "single", "options": ["1", "Other"]}))

    def test_clean(self):
        self.assertEqual(self.codes({"text": "How many reports did you make last week?", "options": ["0", "1-2", "3-9", "Unsure"]},
                                    {"text": "What else should we know?", "type": "open"}), set())

    def test_bad(self):
        with self.assertRaises(ValueError):
            sl.lint({"questions": []})


class Evals(unittest.TestCase):
    def rows(self, *t):
        return [dict(zip(("version", "split", "step", "case", "passed"), x)) for x in t]

    def test_rates_and_regression(self):
        res = er.parse(self.rows(("v1", "hold", "e2e", "1", "1"), ("v1", "hold", "e2e", "2", "0"), ("v2", "hold", "e2e", "1", "no"),
                                 ("v2", "hold", "e2e", "2", "pass"), ("v2", "hold", "e2e", "3", "true")))
        self.assertEqual(er.rates(res)[("v1", "hold", "e2e")], (1, 2))
        self.assertEqual(er.rates(res)[("v2", "hold", "e2e")], (2, 3))
        c = er.compare(res, "v1", "v2")
        self.assertEqual((c["regressed"], c["fixed"], c["shared"], c["only_one_side"]),
                         ([("hold", "e2e", "1")], [("hold", "e2e", "2")], 2, 1))

    def test_bad(self):
        with self.assertRaises(ValueError):
            er.parse(self.rows(("v1", "a", "b", "1", "maybe")))
        with self.assertRaises(ValueError):
            er.compare(er.parse(self.rows(("v1", "a", "b", "1", "1"))), "v1", "v9")


class Ops(unittest.TestCase):
    def test_time_beats_count(self):
        r = ro.rank([{"operation": "reset", "count": "100", "minutes": "2", "automatable": "0.9"},
                     {"operation": "migrate", "count": "20", "minutes": "30", "automatable": "0.5"}])
        self.assertEqual([(x["operation"], x["saved"]) for x in r], [("migrate", 300), ("reset", 180)])

    def test_bad(self):
        for s in ("", "1.2", "nan"):
            with self.assertRaises(ValueError):
                ro.rank([{"operation": "x", "count": "1", "minutes": "1", "automatable": s}])


class CommandLine(unittest.TestCase):
    def run_script(self, rel, content, *args):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "in.txt"
            p.write_text(content, encoding="utf-8")
            return subprocess.run([sys.executable, str(PACK / rel), str(p), *args], capture_output=True, text=True)

    def test_good_and_bad(self):
        cases = [
            ("planning-launches/scripts/launch_slope.py", "date,value\n2026-01-01,1\n2026-01-02,2\n2026-01-05,5\n2026-01-06,6\n", ["--launch", "2026-01-03"]),
            ("reviewing-landing-pages/scripts/page_check.py", "<h1>Hi</h1>", ["--contrast", "#000,#fff"]),
            ("inviting-beta-users/scripts/score_invites.py", "id,fit,pain,effort\na,1,2,3\n", []),
            ("auditing-signup/scripts/signup_funnel.py", "segment,started,completed\nx,10,5\n", []),
            ("finding-build-bottlenecks/scripts/cycle_time.py", "item,a,b\nx,2026-01-01,2026-01-04\n", []),
            ("finding-underserved-outcomes/scripts/outcome_gap.py", "respondent,segment,outcome,importance,satisfaction\na,s,o,5,2\n", []),
            ("linting-surveys/scripts/survey_lint.py", json.dumps({"questions": [{"text": "Why?", "type": "open"}]}), []),
            ("building-ai-evals/scripts/eval_report.py", "version,split,step,case,passed\nv1,h,e,1,1\nv2,h,e,1,0\n", ["--old", "v1", "--new", "v2"]),
            ("ranking-automation-work/scripts/rank_operations.py", "operation,count,minutes,automatable\nx,1,1,1\n", []),
        ]
        for rel, text, args in cases:
            with self.subTest(rel):
                self.assertEqual(self.run_script(rel, text, *args).returncode, 0, rel)
                if "page_check" not in rel:
                    bad = self.run_script(rel, "wrong\n", *args)
                    self.assertEqual(bad.returncode, 1)
                    self.assertIn("Input error", bad.stderr)


if __name__ == "__main__":
    unittest.main()
