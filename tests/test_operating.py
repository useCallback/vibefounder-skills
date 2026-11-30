import importlib.util
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1] / "calculators"


def load(skill, name):
    spec = importlib.util.spec_from_file_location("op_" + name, ROOT / skill / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


cal = load("auditing-founder-time", "calendar_audit")
dd = load("clearing-decision-debt", "decision_debt")
bets = load("ranking-bets", "bets")
pf = load("running-parallel-bets", "portfolio")
gm = load("setting-stretch-goals", "goal_math")
pc = load("planning-okrs", "plan_check")
rl = load("running-one-roadmap", "review_load")
cp = load("planning-engineering-capacity", "capacity")
dr = load("sampling-ground-truth", "defect_rates")
cc = load("planning-closure-or-layoff", "closing_cash")
rd = load("refounding-company", "refound_dip")
lf = load("rehearsing-talks", "laughs")


class Calendar(unittest.TestCase):
    def ev(self, s, e, c, k="meeting"):
        return {"start": "2026-11-02T" + s, "end": "2026-11-02T" + e, "category": c, "kind": k}

    def test_mismatch_and_block(self):  # 1h recruiting, 3h product = 25/75; free 09-10, 11-13, 16-18
        r = cal.audit({"priorities": ["recruiting"], "targets": {"recruiting": 30},
                       "events": [self.ev("10:00", "11:00", "recruiting"), self.ev("13:00", "16:00", "product")]})
        self.assertEqual([c["share_pct"] for c in r["categories"]], [75.0, 25.0])
        self.assertEqual(r["longest_maker_block_by_day"], {"2026-11-02": 2.0})
        self.assertEqual(len(r["alerts"]), 2)

    def test_solo_does_not_break_block(self):
        r = cal.audit({"priorities": ["build"], "events": [self.ev("09:00", "12:00", "build", "solo"), self.ev("11:00", "12:00", "build")]})
        self.assertEqual(r["longest_maker_block_by_day"]["2026-11-02"], 6.0)
        self.assertIn("1 overlapping", r["alerts"][0])

    def test_nested_overlap(self):
        r = cal.audit({"priorities": ["b"], "events": [self.ev("09:00", "12:00", "b"), self.ev("09:30", "10:00", "b"), self.ev("11:00", "11:30", "b")]})
        self.assertIn("2 overlapping", r["alerts"][0])
        self.assertEqual(r["longest_maker_block_by_day"]["2026-11-02"], 6.0)

    def test_outside_hours_and_errors(self):
        r = cal.audit({"priorities": ["x"], "events": [self.ev("19:00", "20:00", "x")]})
        self.assertEqual(r["longest_maker_block_by_day"]["2026-11-02"], 9.0)
        for bad in (self.ev("10:00", "09:00", "x"), {"start": "2026-11-02T09:00+01:00", "end": "2026-11-02T10:00+01:00"}):
            with self.assertRaises(ValueError):
                cal.audit({"priorities": ["x"], "events": [bad]})


class Decisions(unittest.TestCase):
    def test_rank(self):  # 60 days x 4 = 240; 29 days x 10 = 290
        r = dd.analyse({"as_of": "2026-11-30", "decisions": [
            {"name": "A", "raised": "2026-10-01", "people_blocked": 4, "owners": ["x"], "due": "2026-11-29"},
            {"name": "B", "raised": "2026-11-01", "people_blocked": 10, "owners": ["x", "y"]},
            {"name": "C", "raised": "2026-11-01", "decided": "2026-11-08"}]})
        self.assertEqual([(o["name"], o["blocked_person_days"]) for o in r["open"]], [("B", 290), ("A", 240)])
        self.assertEqual(r["open"][0]["flags"], ["2 owners", "no date"])
        self.assertEqual(r["open"][1]["flags"], ["overdue"])
        self.assertEqual((r["oldest_open"], r["median_lag_days_decided"]), ("A", 7))

    def test_unknown_and_bad(self):
        r = dd.analyse({"as_of": "2026-11-30", "decisions": [{"name": "A", "raised": "2026-11-01"}]})
        self.assertIsNone(r["open"][0]["blocked_person_days"])
        with self.assertRaises(ValueError):
            dd.analyse({"as_of": "2026-11-30", "decisions": [{"name": "A", "raised": "2026-12-01"}]})


class Bets(unittest.TestCase):
    def b(self, n, pot, pay, pr, cost):
        return {"name": n, "potential": pot, "care": 5, "advantage": 5, "payoff": pay, "probability": pr, "cost": cost}

    def test_source_example(self):  # 50% of 10M = 5M; 10% of 100M = 10M
        r = bets.rank({"period_burn": 1e6, "bets": [self.b("small", 5, [1e7, 1e7], [.5, .5], 1e5), self.b("big", 9, [1e8, 1e8], [.1, .1], 2e5)]})
        rows = r["ranked_by_potential"]
        self.assertEqual([x["name"] for x in rows], ["big", "small"])
        self.assertEqual([x["expected_value_range"][0] for x in rows], [1e7, 5e6])
        self.assertEqual([x["gate"] for x in rows], ["pass", "pass"])
        self.assertEqual(r["value_ranges_overlap"], [])

    def test_gate(self):
        r = bets.rank({"period_burn": 100, "cash": 50, "bets": [self.b("a", 5, [1, 1000], [0, 1], 20), self.b("b", 4, [9999, 9999], [.1, .2], 50)]})["ranked_by_potential"]
        self.assertEqual([x["gate"] for x in r], ["range", "fail"])
        self.assertTrue(any("RUIN" in f for f in r[1]["flags"]))
        with self.assertRaises(ValueError):
            bets.rank({"period_burn": 1, "bets": [self.b("a", 5, [1, 2], [.5, 1.5], 1)]})


class Portfolio(unittest.TestCase):
    def test_source_numbers(self):
        self.assertEqual(pf.at_least_one(.05, 10)["if_independent_pct"], 40.1)
        self.assertEqual(pf.at_least_one(.05, 100)["if_independent_pct"], 99.4)

    def test_needed(self):  # 0.95^44 = .1047, 0.95^45 = .0994
        self.assertEqual(pf.tests_needed(.05, .9)["tests"], 45)
        self.assertEqual(pf.tests_needed(.5, .75)["tests"], 2)
        with self.assertRaises(ValueError):
            pf.at_least_one(1, 2)


class Goals(unittest.TestCase):
    def test_all(self):
        self.assertEqual(gm.profit(1e11, 20)["annual_profit_needed"], 5e9)
        self.assertEqual(gm.customers(1e8, 12000)["customers_needed"], 8334)
        self.assertEqual(gm.growth(1, 8, 3)["yearly_growth_pct"], 100.0)
        self.assertEqual(gm.score([.7, 1, .4])["average"], .7)
        self.assertIn("no stretch", gm.score([1, 1])["note"])
        with self.assertRaises(ValueError):
            gm.growth(0, 8, 3)


class Plan(unittest.TestCase):
    def test_gaps(self):
        def kr(t, o, d, n):
            return {"text": t, "owner": o, "due": d, "needs": n}
        r = pc.check({"start": "2027-01-01", "end": "2027-03-31", "overload_at": 2, "objectives": [
            {"name": "A", "key_results": [kr("k1", "Ana", "2027-02-01", ["security"]), kr("k2", None, "2027-04-01", ["security"])]}, {"name": "B"}],
            "quiz": {"goals": ["x", "y"], "answers": {"p": ["X", "y"], "q": ["y", "x"], "r": ["z"]}}})
        self.assertEqual(len(r["problems"]), 3)
        self.assertEqual(r["overloaded"], {"security": ["k1", "k2"]})
        self.assertEqual((r["quiz"]["same_goals_same_order"], r["quiz"]["same_goals_any_order"]), (1, 2))
        with self.assertRaises(ValueError):
            pc.check({"start": "2027-01-01", "end": "2026-01-01"})


class Roadmap(unittest.TestCase):
    def p(self, n, c, m, **k):
        return {"name": n, "cadence_weeks": c, "minutes": m, "status": "green", "owner": "a", **k}

    def test_load(self):  # 60/1 + 60/4 + 90/2 = 120 min
        r = rl.load_report({"projects": [self.p("A", 1, 60, depends_on=["B"]), self.p("B", 4, 60, depends_on=["A"]), self.p("C", 2, 90, depends_on=["A", "Z"])]})
        self.assertEqual(r["review_hours_per_week"], 2.0)
        self.assertEqual(r["most_depended_on"][0], ("A", 2))
        self.assertIn("circular dependency: A, B", r["warnings"])
        with self.assertRaises(ValueError):
            rl.load_report({"projects": [self.p("A", 3, 60)]})


class Capacity(unittest.TestCase):
    def s(self, hit, debt=20):
        return {"name": "s", "engineers": 8, "ramped": 6, "announcements": 9, "time_pct": {"keep_running": 80 - debt, "debt": debt, "new_value": 20},
                "dates_due": 100, "dates_hit": hit, "absorb": 2, "planned_hires": 3}

    def test_bands(self):
        self.assertEqual([cp.dashboard({"squads": [self.s(h)]})[0]["date_band"] for h in (90, 89, 85, 84, 80, 70)],
                         ["expected", "fine", "fine", "watch", "worrying", "worrying"])

    def test_flags(self):
        r = cp.dashboard({"squads": [self.s(90, 10)]})[0]
        self.assertEqual(r["announcements_per_ramped_engineer"], 1.5)
        self.assertEqual(len(r["flags"]), 2)
        with self.assertRaises(ValueError):
            cp.dashboard({"squads": [dict(self.s(90), ramped=9)]})


class Defects(unittest.TestCase):
    def test_relative(self):  # 27/200 = 13.5% vs 80/800 = 10% -> +35%
        r = dr.compare([{"category": "multi", "orders": "200", "defects": "27"}, {"category": "single", "orders": "800", "defects": "80"}])
        t = r["categories"][0]
        self.assertEqual((t["category"], t["relative_change_pct"], t["thin"], r["overall_pct"]), ("multi", 35.0, False, 10.7))

    def test_wilson_and_errors(self):  # published value for 5/10: 23.7 to 76.3
        self.assertEqual(dr.wilson(5, 10), (23.7, 76.3))
        with self.assertRaises(ValueError):
            dr.compare([{"category": "a", "orders": "1", "defects": "2"}])


class Closing(unittest.TestCase):
    def test_ledger(self):  # reserve 150k; spare 50k at 2k/day = 25 days
        r = cc.ledger({"as_of": "2026-11-30", "cash": 200000, "monthly_net_burn": 60000, "items": [
            {"name": "severance", "date": "2026-12-31", "amount": -100000}, {"name": "wages", "date": "2026-12-15", "amount": -50000},
            {"name": "maybe", "date": "2026-12-01", "amount": 99999}]})
        self.assertEqual((r["closing_cash"], r["reserve_needed"], r["first_shortfall"]), (50000, 150000, None))
        self.assertEqual(r["last_day_before_reserve_is_touched"], "2026-12-25")
        self.assertEqual(r["uncertain_inflows_ignored"], ["maybe"])

    def test_shortfall_same_day(self):
        r = cc.ledger({"as_of": "2026-11-30", "cash": 10, "monthly_net_burn": 5, "items": [
            {"name": "in", "date": "2026-12-01", "amount": 100, "certain": True}, {"name": "out", "date": "2026-12-01", "amount": -50}]})
        self.assertEqual((r["first_shortfall"], r["lowest_cash"], r["closing_cash"]), ("2026-12-01", -40, 60))
        self.assertEqual(r["last_day_before_reserve_is_touched"], "already passed")


class Refound(unittest.TestCase):
    base = {"cash": 100, "monthly_revenue": 10, "monthly_costs": 20, "revenue_loss_pct": 100, "loss_over_months": 2, "rebuild_months": 3, "buffer_months": 1}

    def test_path(self):  # revenue 5,0,0,0 -> burn 15,20,20,20 -> 85,65,45,25
        r = rd.dip(self.base)
        self.assertEqual((r["cash_at_rebuild_end"], r["cash_at_buffer_end"], r["survives"]), (45, 25, True))
        self.assertEqual(r["months_if_full_loss_now"], 5)

    def test_fails(self):
        self.assertEqual(rd.dip(dict(self.base, cash=50))["cash_out_month"], 3)
        with self.assertRaises(ValueError):
            rd.dip(dict(self.base, revenue_loss_pct=120))


class Laughs(unittest.TestCase):
    def test_plain(self):  # laughs at 0:30 and 1:47 -> gap 77 s; talk 3:00
        r = lf.score("[0:00] hello there\n[0:30] joke one [laugh]\n1:47 joke two (laughter)\n", end=180)
        self.assertEqual((r["laughs"], r["laughs_per_minute"]), (2, .67))
        self.assertEqual(r["longest_gap"], {"seconds": 77.0, "from": "0:30", "to": "1:47"})
        self.assertEqual(r["words_per_laugh"], 3.0)
        self.assertEqual(r["laughs_by_minute"], [1, 1, 0])
        self.assertEqual(len(r["gaps_over_limit"]), 2)

    def test_srt(self):
        r = lf.score("1\n00:00:01,000 --> 00:00:05,000\nhi [laugh]\n\n2\n00:00:50,000 --> 00:01:00,000\nbye\n")
        self.assertEqual((r["minutes"], r["laughs"], r["words_per_laugh"]), (1.0, 1, 2.0))

    def test_errors(self):
        for t in ("no times", "0:30 a\n0:10 b"):
            with self.assertRaises(ValueError):
                lf.score(t)


if __name__ == "__main__":
    unittest.main()
