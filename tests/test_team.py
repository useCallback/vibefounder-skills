import importlib.util
import pathlib
import re
import unittest
from datetime import date

SKILLS = pathlib.Path(__file__).resolve().parents[1] / "calculators"


def load(skill, name):
    spec = importlib.util.spec_from_file_location("team_" + name, SKILLS / skill / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


vs = load("splitting-founder-equity", "vesting")
et = load("evaluating-equity-trades", "equity_trade")
eo = load("explaining-equity-offers", "equity_offer")
eb = load("building-compensation-frameworks", "equity_budget")
cm = load("designing-incentive-plans", "commission")
lp = load("writing-job-posts", "lint_post")
sc = load("designing-hiring-loops", "scorecards")
sv = load("running-culture-surveys", "survey")


class Vesting(unittest.TestCase):
    def grant(self, **k):
        return vs.run({"grants": [{"holder": "A", "shares": 4000000, "price": "0.00001", "start": "2026-01-15", **k}]})["grants"][0]

    def test_source_example(self):  # 25% vested, 3 million bought back for $30
        r = self.grant(leave_dates=["2027-01-15"])["departures"][0]
        self.assertEqual((r["vested"], r["unvested"], float(r["repurchase_cost"])), (1000000, 3000000, 30.0))

    def test_cliff_edges(self):
        rows = self.grant(leave_dates=["2027-01-14", "2027-03-15", "2028-01-15", "2031-01-01"])["departures"]
        self.assertEqual([r["months_served"] for r in rows], [11, 14, 24, 59])
        self.assertEqual([r["vested"] for r in rows], [0, 1166666, 2000000, 4000000])

    def test_month_end(self):
        self.assertEqual(vs.months_served(date(2026, 1, 31), date(2026, 2, 28)), 1)
        self.assertEqual(vs.months_served(date(2026, 1, 31), date(2026, 3, 30)), 1)
        self.assertEqual(vs.add_months(date(2026, 12, 31), 12), date(2027, 12, 31))

    def test_errors(self):
        for bad in ({"leave_dates": ["2025-01-01"]}, {"leave_dates": [], "cliff_months": 60}, {"leave_dates": [], "shares": -1}):
            with self.assertRaises(ValueError):
                self.grant(**bad)


class Trade(unittest.TestCase):
    def test_graham(self):
        self.assertAlmostEqual(et.breakeven(0.30), 0.42857, 4)
        self.assertAlmostEqual(et.breakeven(0.07), 0.07527, 4)
        r = et.hire({"improvement": 1.2, "company_profit": 0.5, "annual_cash_cost": 60000, "valuation": 2000000})
        self.assertEqual((r["break_even_equity_pct"], r["after_company_profit_pct"], r["equity_offer_pct"]), (16.67, 11.11, 6.61))

    def test_cash_too_high(self):
        r = et.hire({"improvement": 1.05, "company_profit": 0.5, "annual_cash_cost": 200000, "valuation": 2000000})
        self.assertTrue(r["cash_alone_exceeds_value"])

    def test_errors(self):
        for n in (0, 1, 7, float("nan")):
            with self.assertRaises(ValueError):
                et.breakeven(n)


class Offer(unittest.TestCase):
    base = {"shares": 20000, "fully_diluted": 2000000, "strike": 0.5}

    def test_dilution(self):  # 10M over 2M shares = 5.00; 20% dilution = 4.00; gain 3.50
        r = eo.run({**self.base, "scenarios": [{"name": "x", "equity_value": 10000000, "dilution": 0.2}]})
        s = r["scenarios"][0]
        self.assertEqual((r["ownership_now_pct"], s["price_per_share"], s["ownership_after_dilution_pct"]), (1.0, 4.0, 0.8))
        self.assertEqual(s["by_time_served"]["month_48"]["gain_before_tax"], 70000)
        self.assertEqual(s["by_time_served"]["month_12"]["vested_shares"], 5000)

    def test_underwater_and_preference(self):
        s = eo.run({**self.base, "scenarios": [{"name": "x", "equity_value": 5000000, "paid_before_common": 5000000}]})["scenarios"][0]
        self.assertFalse(s["worth_exercising"])
        self.assertEqual(s["by_time_served"]["month_48"]["gain_before_tax"], 0)

    def test_error(self):
        with self.assertRaises(ValueError):
            eo.run({**self.base, "scenarios": [{"name": "x", "equity_value": 1, "dilution": 20}]})


class Budget(unittest.TestCase):
    lv = {"L2": {"salary": [90000, 120000], "equity_pct": [0.3, 0.8]}}

    def test_two_percent_each(self):  # five hires at 2% = 10%
        r = eb.run({"pool_pct": 10, "levels": self.lv, "hires": [{"name": f"h{i}", "level": "L2", "salary": 100000, "equity_pct": 2} for i in range(6)]})
        self.assertEqual((r["pool_exhausted_at"], r["listed_first_5_total_pct"], r["above_8pct_first_5"], r["above_10pct_first_10"]), ("h5", "10", True, True))
        self.assertEqual(r["hires"][0]["explain"], ["equity_pct above band"])

    def test_exact_decimal(self):
        r = eb.run({"pool_pct": 0.3, "levels": self.lv, "hires": [{"name": f"h{i}", "level": "L2", "salary": 90000, "equity_pct": 0.1} for i in range(3)]})
        self.assertIsNone(r["pool_exhausted_at"])

    def test_unknown_level(self):
        with self.assertRaises(ValueError):
            eb.run({"pool_pct": 10, "levels": self.lv, "hires": [{"name": "x", "level": "L9", "salary": 1, "equity_pct": 1}]})


class Commission(unittest.TestCase):
    def test_year(self):  # collected 45k less cost 30k = 15k x 20%; signed 40k less 10k = 30k x 20%
        r = cm.run({"monthly_rep_cost": 10000, "rate": 0.2, "scenarios": {"t": {"collected": [0, 15000, 30000], "signed": [40000, 5000, 0]}}})["scenarios"]["t"]
        self.assertEqual(r["payout_by_month"], [0, 0, 3000])
        self.assertEqual(r["cash_left_after_rep_cost_and_payout"], 12000)
        self.assertEqual(r["payout_if_paid_on_signature"], [6000, 0, 0])
        self.assertEqual(r["extra_cash_advanced_if_paid_on_signature"], 6000)

    def test_month(self):
        r = cm.run({"monthly_rep_cost": 10000, "rate": 0.2, "period": "month", "scenarios": {"t": {"collected": [0, 15000, 30000]}}})["scenarios"]["t"]
        self.assertEqual(r["payout_by_month"], [0, 1000, 4000])

    def test_no_double_pay(self):  # earns 2000, slow month, recovers to the same point: nothing new
        self.assertEqual(cm.payouts([20000, 0, 20000], 10000, 0.2, "year"), [2000, 0, 0])

    def test_error(self):
        with self.assertRaises(ValueError):
            cm.run({"monthly_rep_cost": 1, "rate": 20, "scenarios": {"t": {"collected": [1]}}})


class Post(unittest.TestCase):
    def test_share_and_flags(self):
        r = lp.run({"sections": [{"type": "sell", "text": "one two three"}, {"type": "role", "text": "a b c d e young team player"}]})
        self.assertEqual((r["words"], r["sell_share_pct"]), (11, 27.3))
        self.assertIn("sell section is under 30% of the words", r["issues"])
        self.assertEqual([w["why"] for w in r["review_wording"]], ["age"])
        self.assertEqual(r["vague_phrases"], ["team player"])

    def test_word_boundaries(self):
        r = lp.run({"sections": [{"type": "role", "text": "The history of this chemistry"}]})
        self.assertEqual(r["review_wording"], [])


class Scores(unittest.TestCase):
    def s(self, i, c, n, e="clear note with five words"):
        return {"candidate": "C1", "interviewer": i, "competency": c, "score": n, "evidence": e}

    def test_checks(self):
        r = sc.run({"competencies": {"debugging": {"must_have": True}, "writing": {}, "language design": {}},
                    "scores": [self.s("I1", "debugging", 2), self.s("I2", "debugging", 4), self.s("I1", "writing", 3, "good")],
                    "stages": [{"name": "onsite", "entered": 10, "passed": 4, "days": [3, 5, 9]}]})
        c = r["candidates"]["C1"]
        self.assertEqual((c["must_have_below_bar"], c["interviewers_disagree"], c["not_covered"]), (["debugging"], ["debugging"], ["language design"]))
        self.assertEqual(c["no_usable_evidence"], ["I1/writing"])
        self.assertEqual((r["scores_with_evidence_pct"], r["stages"][0]["pass_pct"], r["stages"][0]["median_days"]), (66.7, 40.0, 5))

    def test_rejects(self):
        for comp in ("culture fit", "Age", "likeability"):
            with self.assertRaises(ValueError):
                sc.run({"competencies": {comp: {}}, "scores": []})
        with self.assertRaises(ValueError):
            sc.run({"competencies": {"writing": {}}, "scores": [self.s("I1", "writing", 5)]})
        sc.run({"competencies": {"language design": {}, "stakeholder management": {}, "cost coverage": {}}, "scores": []})


class Survey(unittest.TestCase):
    def rows(self, seg, n, score=9, stay=True):
        return [{"segment": seg, "recommend": score, "here_in_12_months": stay}] * n

    def test_score(self):  # 5 promoters, 5 detractors, 10 passives
        r = sv.run({"responses": self.rows("a", 5) + self.rows("a", 5, 6, None) + self.rows("b", 10, 8, False)})
        self.assertEqual((r["company"]["enps"], r["company"]["plan_to_stay_pct"], r["company"]["unsure_pct"]), (0, 25, 25))
        self.assertEqual(r["hidden_segments"], [])

    def test_subtraction_blocked(self):
        r = sv.run({"responses": self.rows("a", 10) + self.rows("b", 7) + self.rows("c", 2)})
        self.assertEqual((r["hidden_segments"], list(r["segments"])), (["b", "c"], ["a"]))

    def test_tiny(self):
        with self.assertRaises(ValueError):
            sv.run({"responses": self.rows("a", 4)})
        with self.assertRaises(ValueError):
            sv.run({"min_group": 2, "responses": self.rows("a", 9)})


if __name__ == "__main__":
    unittest.main()
