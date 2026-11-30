import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(skill, name):
    spec = importlib.util.spec_from_file_location("sales_" + name, ROOT / f"calculators/{skill}/scripts/{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


le = load("writing-cold-emails", "lint_email")
cp = load("planning-enterprise-close", "close_plan")
pay = load("designing-sales-comp", "payouts")
cap = load("planning-sales-capacity", "capacity")
up = load("selling-to-product-users", "uplift")


class Lint(unittest.TestCase):
    good = ("Subject: Ana, night dispatch\n\nHi Ana,\n\nYour team runs 40 trucks overnight. We cut check calls for two fleets like yours. "
            "Open to 15 minutes on Tuesday?\n\n--\nMina, founder, 1 Example Street\nReply stop to opt out.")

    def test_clean(self):  # by hand: 2 + 6 + 9 + 6 = 23 words; the greeting is not a sentence
        r = le.lint(self.good)
        self.assertEqual((r["words"], r["sentences"], r["questions"], r["links"], r["issues"]), (23, 3, 1, 0, []))

    def test_issues(self):
        r = le.lint("Subject: Re: our call\n\nI love {{company}}. Free? Tuesday? https://a.com https://b.com <b>x</b>")
        text = " | ".join(r["issues"])
        for part in ("Re/Fwd", "2 questions", "2 links", "HTML", "placeholder", 'opens with "I"', "opt out", "postal"):
            self.assertIn(part, text)

    def test_length_boundary(self):
        self.assertFalse(any("75 words" in i for i in le.lint("word " * 75)["issues"]))
        self.assertTrue(any("76 words" in i for i in le.lint("word " * 76)["issues"]))

    def test_empty(self):
        with self.assertRaises(ValueError):
            le.lint("Subject: x\n--\nfooter")


class Close(unittest.TestCase):
    base = {"today": "2026-12-01", "signature": "2026-12-31", "steps": [
        {"name": "security", "days": 10, "owner": "Ana"}, {"name": "legal", "days": 4},
        {"name": "sign", "days": 6, "owner": "Raj", "after": ["security", "legal"]}]}

    def test_hand(self):  # longest path 16 days: 17 Dec; sign starts 25 Dec; security by 15 Dec; legal by 21 Dec
        r = cp.schedule(self.base)
        s = {x["step"]: x for x in r["steps"]}
        self.assertEqual((r["earliest_signature"], r["feasible"]), ("2026-12-17", True))
        self.assertEqual((s["sign"]["start_by"], s["security"]["start_by"], s["legal"]["start_by"]), ("2026-12-25", "2026-12-15", "2026-12-21"))
        self.assertEqual((s["security"]["slack_days"], s["legal"]["slack_days"]), (14, 20))
        self.assertEqual(r["critical_steps"], ["security", "sign"])
        self.assertEqual(s["legal"]["owner"], "NO OWNER")

    def test_late(self):
        r = cp.schedule({**self.base, "signature": "2026-12-10"})
        self.assertEqual((r["feasible"], r["days_short"]), (False, 7))

    def test_errors(self):
        for steps in ([], [{"name": "a", "days": 1, "after": ["a"]}], [{"name": "a", "days": 1, "after": ["z"]}],
                      [{"name": "a", "days": -1}], [{"name": "a", "days": 1}, {"name": "a", "days": 1}]):
            with self.assertRaises(ValueError):
                cp.schedule({**self.base, "steps": steps})


class Payouts(unittest.TestCase):
    p = {"base": 80000, "variable": 80000, "quota": 800000, "giant_deal": 4000000,
         "tiers": [{"up_to": 1.0, "multiplier": 1}, {"up_to": None, "multiplier": 1.5}]}

    def test_hand(self):  # 10% rate; 300% = 80k + 1.6M x 15% = 320k; giant = 80k + 3.2M x 15% = 560k
        c = {x["case"]: x for x in pay.simulate(self.p)["cases"]}
        self.assertEqual([c[k]["commission"] for k in ("1%", "50%", "100%", "300%", "giant deal")], [800, 40000, 80000, 320000, 560000])
        self.assertEqual(c["100%"]["pay_total"], 160000)
        self.assertTrue(any("5x" in f for f in c["giant deal"]["flags"]))
        self.assertEqual(pay.simulate(self.p)["quota_to_on_target_pay"], 5)

    def test_churn_and_cash(self):  # 80k less 40% = 48k; cash collected 40k < 80k
        r = pay.simulate({**self.p, "churned_share": 0.4, "clawback": True, "cash_collected": 0.05})
        c = {x["case"]: x for x in r["cases"]}
        self.assertEqual(c["100%"]["commission_after_churn"], 48000)
        self.assertIn("commission exceeds cash collected", c["100%"]["flags"])

    def test_cap_and_errors(self):
        self.assertEqual(pay.commission({**self.p, "cap": 100000}, 4e6), 100000)
        for bad in ({"quota": 0}, {"tiers": [{"up_to": 1, "multiplier": 1}]}, {"variable": "x"},
                    {"tiers": [{"up_to": 1, "multiplier": 1}, {"up_to": 0.5, "multiplier": 2}, {"up_to": None, "multiplier": 3}]}):
            with self.assertRaises(ValueError):
                pay.simulate({**self.p, **bad})


class Capacity(unittest.TestCase):
    p = {"start": "2027-01", "months": 12, "target": 2000000, "annual_productivity": 1200000, "sales_cycle_months": 4,
         "ramp_curve": [0, 0, 0.5, 0.5], "annual_attrition": 0, "span": 6,
         "reps": [{"name": "A", "start": "2026-01"}, {"name": "B", "start": "2027-07"}]}

    def test_hand(self):  # A 1.2M; B from July: 0, 0, .5, .5, 1, 1 = 3 months x 100k = 300k
        r = cap.plan(self.p)
        self.assertEqual((r["capacity"], r["unsupported_gap"], r["capacity_if_no_ramp_or_attrition"], r["managers_at_peak"]), (1500000, 500000, 1800000, 1))
        self.assertEqual(r["warnings"], [])

    def test_attrition(self):  # 50% a year: 100k x geometric sum = 100k x 0.5 / (1 - 0.5^(1/12)); about 890,812
        r = cap.plan({**self.p, "annual_attrition": 0.5, "reps": [{"name": "A", "start": "2020-01"}]})
        self.assertAlmostEqual(r["capacity"], 100000 * 0.5 / (1 - 0.5 ** (1 / 12)), delta=1)

    def test_end_and_span(self):  # 7 ramped reps, last month 2027-06: 7 x 600k; 2 managers
        r = cap.plan({**self.p, "reps": [{"name": str(i), "start": "2025-01", "end": "2027-06"} for i in range(7)]})
        self.assertEqual((r["capacity"], r["managers_at_peak"]), (4200000, 2))

    def test_warn_and_errors(self):
        self.assertTrue(cap.plan({**self.p, "sales_cycle_months": 9})["warnings"])
        for bad in ({"start": "2027-13"}, {"ramp_curve": [2]}, {"reps": []}, {"span": 0}):
            with self.assertRaises(ValueError):
                cap.plan({**self.p, **bad})


class Uplift(unittest.TestCase):
    def test_t_table(self):
        for df, want in ((1, 12.706), (2, 4.303), (10, 2.228), (30, 2.042)):
            self.assertAlmostEqual(up.t_crit(df), want, 2)

    def test_hand(self):  # growth .2,.4 (mean .3, var .02) vs 0,.2 (mean .1, var .02): se = sqrt(.02), df = 2
        r = up.compare({"contacted": [{"start": 100, "end": 120}, {"start": 100, "end": 140}],
                        "control": [{"start": 100, "end": 100}, {"start": 100, "end": 120}]})
        self.assertEqual(r["uplift"], 0.2)
        self.assertAlmostEqual(r["interval_95"][0], 0.2 - 4.3027 * 0.02 ** 0.5, 3)
        self.assertEqual(r["verdict"], "no clear difference")
        self.assertEqual(len(r["warnings"]), 2)

    def test_clear_and_errors(self):
        a = [{"start": 10, "end": 20 + i % 2} for i in range(30)]
        b = [{"start": 10, "end": 10 + i % 2} for i in range(30)]
        r = up.compare({"randomized": True, "contacted": a, "control": b})
        self.assertEqual((r["verdict"], r["warnings"]), ("contacted accounts grew more", []))
        for bad in ([], [{"start": 0, "end": 1}] * 2, [{"start": 1}] * 2):
            with self.assertRaises(ValueError):
                up.compare({"contacted": bad, "control": b})


if __name__ == "__main__":
    unittest.main()
