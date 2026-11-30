import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[1] / "calculators"


def load(skill, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / skill / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


w8 = load("preparing-w8-form", "w8_dates")
e83 = load("preparing-83b-election", "election_83b")
f5472 = load("preparing-form-5472-records", "ledger_5472")
nexus = load("mapping-indirect-tax", "nexus_monitor")
usage = load("testing-usage-billing-tax", "usage_tax")
rec = load("auditing-corporate-records", "reconcile")


class W8(unittest.TestCase):
    def test_irs_examples(self):  # iw8ben 2015 -> 2018; iw8bene 2014 -> 2017
        self.assertEqual(w8.dates("2015-09-30")["general_validity_ends"], "2018-12-31")
        self.assertEqual(w8.dates("2014-09-30")["general_validity_ends"], "2017-12-31")

    def test_year_edges_and_change(self):
        self.assertEqual(w8.dates("2026-01-01")["general_validity_ends"], "2029-12-31")
        self.assertEqual(w8.dates("2026-12-31", "2027-02-01")["change_notice_by"], "2027-03-03")
        with self.assertRaises(ValueError):
            w8.dates("2026-12-31", "2026-12-30")


class Election(unittest.TestCase):
    def run_it(self, **k):
        d = {"transfer_date": "2026-11-20", "quantity": 4000000, "fmv_per_share": "0.00001", "price_per_share": "0.00001",
             "today": "2026-11-30"}
        return e83.calculate({**d, **k})

    def test_deadline(self):  # 2026-12-20 is a Sunday
        r = self.run_it()
        self.assertEqual((r["plan_for_day_30"], r["weekend_rolled_postmark_date"], r["days_left"]), ("2026-12-20", "2026-12-21", 20))

    def test_boxes(self):  # 4,000,000 x 0.00001 = 40; x 0.0001 = 400
        r = self.run_it()
        self.assertEqual([float(r[k]) for k in ("box_6c_total_fmv", "box_7c_total_paid", "box_8_income")], [40, 40, 0])
        self.assertEqual(float(self.run_it(fmv_per_share="0.0001")["box_8_income"]), 360)

    def test_late_and_errors(self):
        self.assertIn("WEEKEND", self.run_it(today="2026-12-21")["status"])
        self.assertIn("PAST", self.run_it(today="2026-12-22")["status"])
        with self.assertRaises(ValueError):
            self.run_it(quantity=0)


class Ledger(unittest.TestCase):
    row = {"date": "2026-03-02", "party": "A", "party_foreign": True, "kind": "monetary", "category": "services",
           "direction": "paid", "amount": "1000", "currency": "EUR", "usd_per_unit": "1.10", "evidence": "x.pdf"}

    def build(self, rows, ent="c_corp", **k):
        return f5472.build({"entity_type": ent, "tax_year": ["2026-01-01", "2026-12-31"], "rows": rows, **k})

    def test_total_and_fx(self):  # 1000 x 1.10 + 50 = 1150
        r = self.build([self.row, {**self.row, "amount": "50", "currency": "USD"}])
        self.assertEqual(r["lines"][0]["usd"], "1150.00")
        self.assertEqual(r["flags"], [])
        self.assertTrue(r["lines"][0]["at_or_below_50000"])

    def test_flags(self):
        r = self.build([{**self.row, "usd_per_unit": None, "evidence": ""}, {**self.row, "date": "2025-12-31"},
                        {**self.row, "kind": "de_other", "party_foreign": None}])
        text = " ".join(r["flags"])
        for s in ("exchange rate", "no evidence", "outside the tax year", "foreign-owned US DE", "unknown"):
            self.assertIn(s, text)

    def test_de_part_v_and_parties(self):
        r = self.build([{**self.row, "kind": "de_other"}, {**self.row, "party": "B"}], "foreign_owned_us_de")
        self.assertEqual({x["form_part"] for x in r["lines"]}, {"Part IV", "Part V"})
        self.assertEqual(r["separate_forms_to_discuss"], 2)

    def test_loans(self):  # (0 + 6000 + 12000) / 3 = 6000
        r = self.build([], loans=[{"party": "A", "direction": "borrowed", "monthly_usd": ["0", "6000", "12000"]}])
        self.assertEqual(r["loans"][0]["average_usd"], "6000.00")
        with self.assertRaises(ValueError):
            self.build([{**self.row, "amount": "-1"}])


class Nexus(unittest.TestCase):
    def check(self, rows, **k):
        rule = {"jurisdiction": "XX", "amount": 100, "count": 2, "logic": "or", "comparison": "over", "window": "rolling_12m",
                "include_marketplace": False, "verified_on": "2026-11-30", "source": "u", **k}
        return nexus.check(rows, {"as_of": "2026-11-30", "rules": [rule]})

    def s(self, d, a, m="no", j="XX"):
        return {"date": d, "jurisdiction": j, "amount": a, "marketplace": m}

    def test_window(self):
        self.assertEqual(nexus.window("rolling_12m", date(2026, 11, 30)), (date(2025, 12, 1), date(2026, 11, 30)))
        self.assertEqual(nexus.window("rolling_12m", date(2028, 2, 29)), (date(2027, 3, 1), date(2028, 2, 29)))
        r = self.check([self.s("2025-11-30", "500"), self.s("2025-12-01", "40")])["results"][0]
        self.assertEqual((r["sales"], r["crossed"]), ("40", False))

    def test_logic_and_marketplace(self):
        rows = [self.s("2026-05-01", "100"), self.s("2026-05-02", "60", "yes"), self.s("2026-05-03", "-10")]
        self.assertFalse(self.check(rows)["results"][0]["crossed"])
        r = self.check(rows, include_marketplace=True)["results"][0]
        self.assertEqual((r["sales"], r["transactions"], r["crossed"]), ("150", 2, True))
        self.assertFalse(self.check(rows, include_marketplace=True, logic="and")["results"][0]["crossed"])
        self.assertTrue(self.check([self.s("2026-05-01", "100")], comparison="at_least")["results"][0]["crossed"])

    def test_gaps(self):
        r = self.check([self.s("2026-05-01", "1", j="YY")], source="")
        self.assertEqual((r["no_rule_for"], r["results"][0]["status"]), (["YY"], "UNVERIFIED RULE"))
        with self.assertRaises(ValueError):
            self.check([], amount=None)


class Usage(unittest.TestCase):
    def test_zero_rounding(self):  # 0.02 x 20% = 0.004 -> 0; invoice 2000 x 20% = 400
        r = usage.simulate({"lines": [{"name": "a", "unit_amount": "0.02", "events": 100000, "rate": "0.20"}]})
        self.assertEqual(float(r["total_gap"]), 400)

    def test_over_collection(self):  # 0.03 x 20% = 0.006 -> 0.01 x 1000 = 10 against 6
        r = usage.simulate({"lines": [{"name": "a", "unit_amount": "0.03", "events": 1000, "rate": "0.20"}]})
        self.assertEqual(float(r["total_gap"]), -4)
        with self.assertRaises(ValueError):
            usage.simulate({"lines": [{"name": "a", "unit_amount": "1", "events": 1, "rate": "20"}]})


class Records(unittest.TestCase):
    def test_clean(self):
        h = {"name": "A", "issued": 100, "vested": 25, "agreement_signed": True, "purchase_paid": True, "board_approved": True}
        r = rec.reconcile({"authorized": 120, "reserved_pool": 20, "holders": [h], "cap_table": {"A": 100},
                           "contributors": [{"name": "D", "assignment_signed": True}]})
        self.assertEqual((r["issues"], r["authorized_left"]), ([], 0))

    def test_defects(self):
        h = {"name": "A", "issued": 100, "vested": 25, "repurchased": 80, "agreement_signed": False, "board_approved": True}
        r = rec.reconcile({"authorized": 30, "reserved_pool": 20, "holders": [h], "cap_table": {"A": 100, "B": 5},
                           "contributors": [{"name": "D", "work": "logo", "assignment_signed": None}]})
        text = " ".join(x["issue"] for x in r["issues"])
        for s in ("repurchase payment", "vested shares", "signature missing", "purchase payment not proven",
                  "cap table 100 but records 20", "cap table 5 but records 0", "exceeds authorized",
                  "IP assignment not proven (logo)"):
            self.assertIn(s, text)


class Cli(unittest.TestCase):
    def test_bad_input_is_clear(self):
        for skill, name in (("preparing-83b-election", "election_83b"), ("preparing-form-5472-records", "ledger_5472"),
                            ("testing-usage-billing-tax", "usage_tax"), ("auditing-corporate-records", "reconcile")):
            with tempfile.TemporaryDirectory() as t:
                p = pathlib.Path(t) / "i.json"
                p.write_text("{}", encoding="utf-8")
                r = subprocess.run([sys.executable, str(ROOT / skill / "scripts" / f"{name}.py"), str(p)],
                                   capture_output=True, text=True)
                self.assertEqual(r.returncode, 1, name)
                self.assertIn("Input error", r.stderr)


if __name__ == "__main__":
    unittest.main()
