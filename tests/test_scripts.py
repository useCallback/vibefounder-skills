import importlib.util
import pathlib
import unittest
from datetime import date, timedelta
from decimal import Decimal as D

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(skill, name):
    spec = importlib.util.spec_from_file_location(name, next(ROOT.glob(f"calculators/{skill}/scripts/{name}.py")))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ft = load("calculating-delaware-franchise-tax", "franchise_tax")
dl = load("modeling-dilution", "dilution")
rw = load("modeling-runway", "runway")
co = load("diagnosing-retention", "cohorts")
fn = load("finding-first-customers", "funnel")
cal = load("planning-us-compliance", "calendar_us")


class Franchise(unittest.TestCase):
    def test_state_examples(self):  # worked examples on corp.delaware.gov/frtaxcalc
        self.assertEqual(ft.authorized_method(10005), 335)
        self.assertEqual(ft.authorized_method(100000), 1015)
        r = ft.calculate({"classes": [{"authorized": 1000000, "par": 1}, {"authorized": 250000, "par": 5}], "issued": 485000, "gross_assets": 1000000})
        self.assertEqual(r["assumed_par"], D("2.061856"))
        self.assertEqual(r["assumed_par_capital"], D("3311856.00"))
        self.assertEqual(r["assumed_par_tax"], 1600)

    def test_boundaries(self):
        self.assertEqual([ft.authorized_method(n) for n in (1, 5000, 5001, 10000, 10001)], [175, 175, 250, 250, 335])
        self.assertEqual(ft.authorized_method(10**9), 200000)

    def test_typical_startup(self):
        r = ft.calculate({"classes": [{"authorized": 10000000, "par": 0.00001}], "issued": 8000000, "gross_assets": 100000})
        self.assertEqual((r["authorized_shares_tax"], r["lower_tax"], r["total_with_report"]), (85165, 400, 450))

    def test_errors(self):
        with self.assertRaises(ValueError):
            ft.calculate({"classes": [{"authorized": 10, "par": 1}], "issued": 11, "gross_assets": 1})
        self.assertFalse(ft.calculate({"classes": [{"authorized": 10000000, "par": None}], "issued": 1, "gross_assets": 1})["both_methods_compared"])


class Dilution(unittest.TestCase):
    def pct(self, r):
        return {x["holder"]: x["after_pct"] for x in r["cap_table"]}

    def test_no_safes(self):  # 9M shares, $2M on $8M pre => 20%
        p = self.pct(dl.solve({"holders": {"F": 9e6}, "round": {"investment": 2e6, "pre_money": 8e6}}))
        self.assertAlmostEqual(p["New investor"], 20, 3)

    def test_post_money_safe(self):  # 500k/5M = 10% before the round; hand calc: 72/8/20
        r = dl.solve({"holders": {"F": 9e6}, "safes": [{"name": "A", "amount": 5e5, "cap": 5e6}], "round": {"investment": 2e6, "pre_money": 8e6}})
        p = self.pct(r)
        self.assertAlmostEqual(r["safe_ownership_before_new_money_pct"], 10, 3)
        self.assertAlmostEqual(p["F"], 72, 3); self.assertAlmostEqual(p["SAFE: A"], 8, 3)

    def test_cap_above_round_uses_round_price(self):
        r = dl.solve({"holders": {"F": 9e6}, "safes": [{"name": "A", "amount": 4e5, "cap": 5e7}], "round": {"investment": 2e6, "pre_money": 8e6}})
        self.assertAlmostEqual(self.pct(r)["SAFE: A"], 4, 3)  # 400k / 10M post

    def test_discount(self):  # 400k at 20% off buys 500k of value: 5% of 10M
        r = dl.solve({"holders": {"F": 9e6}, "safes": [{"name": "A", "amount": 4e5, "discount": 0.2}], "round": {"investment": 2e6, "pre_money": 8e6}})
        self.assertAlmostEqual(self.pct(r)["SAFE: A"], 5, 3)

    def test_pool_and_sum(self):
        r = dl.solve({"holders": {"F": 9e6}, "unissued_pool": 1e6, "safes": [{"name": "A", "amount": 5e5, "cap": 5e6}],
                      "round": {"investment": 2e6, "pre_money": 8e6, "post_pool_percent": 10}})
        p = self.pct(r)
        self.assertAlmostEqual(p["Unissued pool"], 10, 2)
        self.assertAlmostEqual(sum(p.values()), 100, 2)
        self.assertAlmostEqual(p["New investor"], 20, 3)

    def test_impossible(self):
        with self.assertRaises(ValueError):
            dl.solve({"holders": {"F": 9e6}, "safes": [{"amount": 5e6, "cap": 5e6}], "round": {"investment": 1e6, "pre_money": 8e6}})


class Runway(unittest.TestCase):
    base = {"as_of": "2026-12-01", "cash": 1000000, "monthly_revenue": 0, "monthly_expenses": 100000}

    def test_simple(self):  # $1M at $100k burn = 10 months
        r = rw.run(self.base)
        self.assertEqual(r["simple_runway_months"], 10)
        self.assertEqual(r["cases"]["as_stated"]["cash_out_month"], 11)

    def test_alive(self):
        r = rw.run({**self.base, "monthly_revenue": 50000, "monthly_revenue_growth": 0.15})
        self.assertTrue(r["cases"]["as_stated"]["default_alive"])
        self.assertFalse(r["cases"]["zero_growth"]["default_alive"])

    def test_profitable(self):
        self.assertIsNone(rw.run({**self.base, "monthly_revenue": 200000})["simple_runway_months"])


class Cohorts(unittest.TestCase):
    def rows(self, stay):
        out = []
        for u in range(100):
            for k in range(8):
                if k == 0 or stay(u, k):
                    out.append((str(u), date(2026, 1, 5) + timedelta(weeks=k)))
        return out

    def run_verdict(self, stay):
        t, c = co.analyze(self.rows(stay), "week", date(2026, 3, 1))
        return co.verdict(t, c)

    def test_shapes(self):
        self.assertIn("looks flat", self.run_verdict(lambda u, k: u < 20))
        self.assertIn("still falling", self.run_verdict(lambda u, k: u < 100 - 12 * k))
        self.assertIn("reached zero", self.run_verdict(lambda u, k: False))

    def test_small(self):
        t, c = co.analyze([("a", date(2026, 1, 5))], "week", date(2026, 3, 1))
        self.assertIn("not enough", co.verdict(t, c))

    def test_week_boundary(self):  # Mon 5 Jan and Sun 11 Jan 2026 share a week
        self.assertEqual(co.idx(date(2026, 1, 5), "week"), co.idx(date(2026, 1, 11), "week"))
        self.assertNotEqual(co.idx(date(2026, 1, 11), "week"), co.idx(date(2026, 1, 12), "week"))


class Funnel(unittest.TestCase):
    def test_plan(self):  # 1 customer at 10%/25%/10%/50% = 800 sent
        self.assertEqual(fn.plan(1, [0.5, 0.1, 0.25, 0.1]), [800, 400, 40, 10, 1])

    def test_zero_is_not_failure(self):
        self.assertAlmostEqual(fn.upper_rate(0, 100), 0.0295, 3)


class Calendar(unittest.TestCase):
    def get(self, d, name):
        return next(x for x in cal.build(d)["items"] if name in x["item"])

    def test_dates(self):
        d = {"tax_year_end": "2026-12-31", "stock_transfer_dates": {"A": "2026-11-20"}, "stock_subject_to_vesting": True}
        self.assertEqual(self.get(d, "83(b)")["date"], "2026-12-20")
        self.assertEqual(self.get(d, "Delaware")["date"], "2027-03-01")
        self.assertEqual(self.get(d, "1120")["date"], "2027-04-15")
        self.assertEqual(cal.form_1120_due(date(2026, 6, 30)), date(2026, 9, 15))

    def test_5472(self):
        b = {"tax_year_end": "2026-12-31", "foreign_person_owns_25pct": "yes"}
        self.assertEqual(self.get({**b, "related_party_transactions": "yes"}, "5472")["status"], "LIKELY REQUIRED")
        self.assertEqual(self.get({**b, "related_party_transactions": "no"}, "5472")["status"], "LIKELY NOT REQUIRED")
        self.assertEqual(self.get(b, "5472")["status"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
