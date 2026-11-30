import importlib.util
import pathlib
import re
import unittest
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[1]
PACK = ROOT / "calculators"


def load(skill, name):
    spec = importlib.util.spec_from_file_location("fr_" + name, PACK / skill / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dl = load("modeling-dilution", "dilution")
rw = load("modeling-runway", "runway")
vf = load("checking-venture-fit", "venture_fit")
ra = load("funding-without-equity", "ramen")
rs = load("sizing-rounds", "round_size")
rc = load("planning-raise-calendars", "raise_calendar")
pl = load("building-investor-pipelines", "pipeline")
pc = load("building-pitch-ladders", "pitch_check")
nt = load("modeling-convertible-notes", "notes")
wf = load("explaining-term-sheets", "waterfall")
dn = load("replanning-for-downturns", "downturn")
cp = load("managing-startup-cash", "cash_plan")
po = load("negotiating-acquisitions", "payout")
aq = load("running-acquihires", "acquihire")


class DilutionExamples(unittest.TestCase):
    def pct(self, r):
        return {x["holder"]: x["after_pct"] for x in r["cap_table"]}

    def test_nathoo_example(self):  # E 9.9M, S 10M*.15/.85, total (E+S)/(1-.25-.10) = 17.946M; founders 9.25M
        p = self.pct(dl.solve({"holders": {"Founders": 9.25e6, "Options": 6.5e5}, "unissued_pool": 1e5,
                               "safes": [{"name": "1", "amount": 5e5, "cap": 1e7}, {"name": "2", "amount": 1e6, "cap": 1e7}],
                               "round": {"investment": 5e6, "pre_money": 1.5e7, "post_pool_percent": 10}}))
        total = (9.9e6 + 1e7 * 0.15 / 0.85) / 0.65
        self.assertAlmostEqual(p["Founders"], 100 * 9.25e6 / total, 2)
        self.assertAlmostEqual(p["Founders"], 51.5, 1)

    def test_graham_series_a(self):  # 1950 shares: VC 650, founders 250 each, pool 264, angel 200, uncle 50, employee 36
        p = self.pct(dl.solve({"holders": {"F1": 250, "F2": 250, "F3": 250, "Angel": 200, "Uncle": 50, "Employee": 36},
                               "unissued_pool": 164, "round": {"investment": 2e6, "pre_money": 4e6, "post_pool_percent": 264 / 19.5}}))
        for k, v in (("New investor", 33.3), ("F1", 12.8), ("Unissued pool", 13.5), ("Angel", 10.3), ("Uncle", 2.6), ("Employee", 1.8)):
            self.assertAlmostEqual(p[k], v, delta=0.06)

    def test_graham_angel(self):  # $50k at $1M pre = 1/21
        p = self.pct(dl.solve({"holders": {"F": 1000}, "round": {"investment": 5e4, "pre_money": 1e6}}))
        self.assertAlmostEqual(p["New investor"], 4.7619, 3)


class RunwayFlips(unittest.TestCase):
    base = {"as_of": "2026-12-01", "cash": 1000000, "monthly_revenue": 0, "monthly_expenses": 100000}

    def flips(self, **kw):
        return rw.run({**self.base, **kw})["to_reach_default_alive"]

    def test_no_revenue(self):  # growth on zero revenue cannot help; only zero cost does
        f = self.flips()
        self.assertIsNone(f["minimum_monthly_growth_at_current_costs"])
        self.assertAlmostEqual(f["maximum_monthly_expenses_at_current_growth"], 0, 1)

    def test_flat_revenue(self):  # without growth the limit is revenue itself
        self.assertLess(abs(self.flips(monthly_revenue=60000)["maximum_monthly_expenses_at_current_growth"] - 60000), 1)

    def test_growth_boundary(self):
        g = self.flips(monthly_revenue=50000)["minimum_monthly_growth_at_current_costs"]
        self.assertTrue(rw.simulate(1e6, 5e4, 1e5, g + 1e-4, 1)["default_alive"])
        self.assertFalse(rw.simulate(1e6, 5e4, 1e5, g - 1e-4, 1)["default_alive"])

    def test_headroom(self):
        f = self.flips(monthly_revenue=150000)
        self.assertEqual(f["minimum_monthly_growth_at_current_costs"], 0)
        self.assertLess(abs(f["maximum_monthly_expenses_at_current_growth"] - 150000), 1)


class VentureFit(unittest.TestCase):
    def test_nfx_examples(self):
        r = vf.run({"funds": [{"name": "A", "fund_size": 1e8, "check": 5e6, "post_money": 1e8, "ownership_at_exit": 0.10, "band": [0.1, 0.3]}],
                    "payoff": {"exit": 1e9, "ownership": 0.2, "carry": 0.2, "partners": 5}})
        f = r["funds"][0]
        self.assertEqual(f["ownership_bought_pct"], 5)
        self.assertFalse(f["inside_band"])
        self.assertEqual(f["required_exit_to_return_fund"], 10**9)
        self.assertIsNotNone(f["note"])
        self.assertAlmostEqual(r["partner_payoff_before_tax_and_dilution"], 8e6, 2)

    def test_market(self):  # 40000*.1*12*500 = 24M, x .8 = 19.2M
        m = vf.run({"market": {"customers": 40000, "share": 0.1, "uses_per_year": 12, "revenue_per_use": 500, "gross_margin": 0.8}})["market"]
        self.assertEqual((m["annual_revenue"], m["annual_gross_profit"], m["passes_100m_gross_profit_screen"]), (24e6, 19.2e6, False))

    def test_multiple(self):  # $500k for 10% = $5M post; 10x = $50M
        f = vf.run({"target_multiple": 10, "funds": [{"name": "A", "fund_size": 1e7, "check": 5e5, "post_money": 5e6}]})["funds"][0]
        self.assertEqual(f["value_needed_for_target_multiple_before_dilution"], 50_000_000)

    def test_errors(self):
        for bad in ({}, {"market": {"customers": 1, "share": 2, "uses_per_year": 1, "revenue_per_use": 1}},
                    {"funds": [{"fund_size": 1e8, "check": 2, "post_money": 1}]}):
            with self.assertRaises(ValueError):
                vf.run(bad)


class Ramen(unittest.TestCase):
    def test_gap(self):  # 6000/.8 = 7500; have 4500; gap 3000
        r = ra.run({"living_costs": 4000, "fixed_costs": 2000, "contribution_margin": 0.8, "cash": 30000, "product_revenue": 3000, "service_revenue": 1500})
        self.assertEqual((r["required_monthly_revenue"], r["gap"]), (7500, 3000))
        self.assertEqual((r["cash_lasts"], r["cash_out_in_month"]), (False, 13))  # -2400 a month: 12.5 months

    def test_covered(self):
        r = ra.run({"living_costs": 1000, "fixed_costs": 0, "contribution_margin": 1, "product_revenue": 1000})
        self.assertEqual((r["months_until_covered"], r["covered_by_product_alone"]), (0, True))

    def test_growth(self):  # need 2000; 1000 doubles once; month 0 costs 1000 of cash
        r = ra.run({"living_costs": 2000, "fixed_costs": 0, "contribution_margin": 1, "product_revenue": 1000, "product_growth": 1, "cash": 1000})
        self.assertEqual((r["months_until_covered"], r["lowest_cash"], r["cash_lasts"]), (1, 0, True))

    def test_error(self):
        with self.assertRaises(ValueError):
            ra.run({"living_costs": 1, "fixed_costs": 1, "contribution_margin": 0})


class RoundSize(unittest.TestCase):
    def test_graham_ceiling(self):
        self.assertEqual(rs.run({"upper_bound": {"hires": 20, "cost_per_month": 15000, "months": 18}})["upper_bound"], 5_400_000)

    def test_tier(self):  # 24*9000+20000=236k; buffer 6*40k=240k; less 50k = 426k; / 4.426M = 9.625%
        t = rs.run({"cost_per_headcount_month": 9000, "raise_buffer_months": 6, "tiers": [
            {"name": "s", "milestones": [{"name": "p", "headcount_months": 24, "other_cost": 20000}], "ending_net_burn": 40000,
             "cash_available": 50000, "pre_money": 4e6}]})["tiers"][0]
        self.assertEqual((t["milestone_cost"], t["buffer_cost"], t["raise_needed"]), (236000, 240000, 426000))
        self.assertAlmostEqual(t["dilution_pct"], 9.62, delta=0.01)

    def test_step_up(self):  # $30M post -> $50M
        t = rs.run({"cost_per_headcount_month": 1, "raise_buffer_months": 0, "tiers": [
            {"name": "x", "milestones": [{"name": "m", "other_cost": 1e7}], "pre_money": 2e7}]})["tiers"][0]
        self.assertEqual(t["next_pre_money_at_least"], 50_000_000)

    def test_error(self):
        with self.assertRaises(ValueError):
            rs.run({})


class RaiseCalendar(unittest.TestCase):
    d = {"as_of": "2026-12-01", "cash": 900000, "net_burn_last_months": [70000, 80000, 75000, 75000], "checks_needed": 8, "conversion": 0.04}

    def test_numbers(self):  # 900/75 = 12 months; 8/.04 = 200 calls = 100 hours = 20 weeks at 10
        r = rc.run(self.d)
        self.assertEqual((r["runway_months"], r["zero_cash_date"]), (12, "2027-12-01"))
        self.assertEqual((r["conversations"], r["meeting_hours"], r["weeks_of_meetings"]), (200, 100, 20))
        self.assertEqual(r["dates"]["begin_serious_preparation"]["date"], "2027-03-01")
        self.assertEqual(r["dates"]["latest_normal_raise_start"]["date"], "2027-06-01")

    def test_seasons(self):
        self.assertEqual(rc.nth_weekday(2026, 9, 0, 1), date(2026, 9, 7))
        self.assertEqual(rc.nth_weekday(2026, 11, 3, 4), date(2026, 11, 26))
        days = (date(2026, 2, 1), date(2026, 5, 1), date(2026, 7, 1), date(2026, 10, 1), date(2026, 12, 1), date(2027, 1, 2))
        self.assertEqual([rc.season(x).split()[0] for x in days], ["hot", "slower", "thin,", "hot", "nearly", "nearly"])

    def test_month_end(self):
        self.assertEqual(rc.back(date(2027, 11, 30), 9), date(2027, 2, 28))
        self.assertEqual(rc.back(date(2028, 8, 31), 6), date(2028, 2, 29))
        self.assertEqual(rc.back(date(2027, 12, 15), 12), date(2026, 12, 15))

    def test_profitable_and_error(self):
        self.assertIsNone(rc.run({**self.d, "net_burn_last_months": [-1, -1, -1]})["zero_cash_date"])
        with self.assertRaises(ValueError):
            rc.run({**self.d, "net_burn_last_months": [1]})
        self.assertTrue(rc.run({**self.d, "cash": 300000})["red_flag"])


class Pipeline(unittest.TestCase):
    def test_rank_and_money(self):
        r = pl.run({"as_of": "2026-12-01", "target": 1e6, "investors": [
            {"name": "Follower", "status": "talking", "p_yes": 0.9, "p_first": 0.5, "check": 1e6, "leads": False, "next_step_due": "2026-12-05"},
            {"name": "Lead", "status": "talking", "p_yes": 0.2, "p_first": 0.1, "check": 5e5, "leads": True, "next_step_due": "2026-11-28"},
            {"name": "Bargain", "status": "contacted", "p_yes": 0.9, "p_first": 0.9, "check": 1e6, "leads": True, "valuation_sensitive": True},
            {"name": "Verbal", "status": "verbal", "p_yes": 0.5, "check": 2e5, "leads": False, "next_step_due": "2026-12-09"},
            {"name": "Paid", "status": "cash", "check": 1e5}, {"name": "Rival", "check": 1e6, "p_yes": 0.5, "conflict": True}]})
        self.assertEqual([x["name"] for x in r["call_order"]], ["Lead", "Follower", "Verbal", "Bargain"])
        self.assertEqual((r["banked"], r["promised_not_banked"], r["still_to_bank"]), (1e5, 2e5, 9e5))
        self.assertEqual({x["name"]: x["problem"] for x in r["stale"]}, {"Lead": "3 days overdue", "Bargain": "no agreed next step"})
        self.assertEqual(r["excluded"], ["Rival"])

    def test_errors(self):
        for bad in ({"name": "x", "status": "maybe", "check": 1}, {"name": "x", "check": 1, "p_yes": 0.1, "p_first": 0.2}):
            with self.assertRaises(ValueError):
                pl.run({"as_of": "2026-12-01", "target": 1, "investors": [bad]})


class PitchCheck(unittest.TestCase):
    def test_count(self):
        r = pc.analyze("We fix bikes for schools. We basically have a platform with 12 schools and $3,000 monthly sales.", 30)
        self.assertEqual((r["words"], r["first_sentence_words"], r["number_count"]), (17, 5, 2))
        self.assertEqual((r["jargon"], r["hedges"], r["fits"]), (["platform"], ["basically"], True))

    def test_cut(self):  # 260 words at 130 wpm = 120 s; a 60 s limit allows 130
        r = pc.analyze("word " * 260, 60)
        self.assertEqual((r["estimated_seconds"], r["words_to_cut"], r["fits"]), (120, 130, False))

    def test_error(self):
        with self.assertRaises(ValueError):
            pc.analyze("  ", 30)


class Notes(unittest.TestCase):
    d = {"fully_diluted_shares": 1e7, "notes": [{"name": "A", "principal": 5e5, "rate": 0.05, "issued": "2026-01-01", "maturity": "2028-01-01", "cap": 5e6, "discount": 0.2}],
         "rounds": [{"name": "r", "date": "2027-01-01", "pre_money": 8e6, "investment": 2e6}],
         "sales": [{"name": "low", "date": "2027-01-01", "price": 1e6}, {"name": "high", "date": "2027-01-01", "price": 2e7}], "cash_at_maturity": 1e5}

    def test_round(self):  # owed 525k; cap price .50 beats .64; 1.05M shares; total 10+1.05+2.5 = 13.55M
        r = nt.run(self.d)["rounds"][0]
        n = r["notes"][0]
        self.assertEqual((n["owed"], n["price"], n["basis"], n["shares"]), (525000, 0.5, "cap", 1050000))
        self.assertAlmostEqual(r["existing_pct"], 100 * 10 / 13.55, 3)

    def test_discount_wins(self):  # pre 5M -> .50 price, discount .40 < cap .50
        n = nt.run({**self.d, "rounds": [{"date": "2027-01-01", "pre_money": 5e6, "investment": 1e6}]})["rounds"][0]["notes"][0]
        self.assertEqual((n["basis"], n["price"]), ("discount", 0.4))

    def test_inside_pre_money(self):  # new investor then owns exactly 20%
        self.assertAlmostEqual(nt.run({**self.d, "pre_money_includes_notes": True})["rounds"][0]["new_investor_pct"], 20, 3)

    def test_cap_includes_notes(self):  # s = 525k*(10M+s)/5M -> s = 1.05M/.895
        n = nt.run({**self.d, "cap_includes_notes": True})["rounds"][0]["notes"][0]
        self.assertAlmostEqual(n["shares"], 1.05e6 / 0.895, -1)

    def test_sale_and_maturity(self):
        r = nt.run(self.d)
        low, high = r["sales"]
        self.assertEqual((low["left_if_repaid"], low["holders_as_a_group_would_prefer"]), (475000, "repayment"))
        self.assertAlmostEqual(high["notes_if_all_convert_at_cap"], 2e7 * 1.05 / 11.05, 1)
        self.assertEqual(high["holders_as_a_group_would_prefer"], "convert")
        m = r["maturity"][0]
        self.assertEqual((m["owed"], m["cash_covers_it_alone"], m["shares_if_converted_at_cap"]), (550000, False, 1100000))

    def test_error(self):
        with self.assertRaises(ValueError):
            nt.run({**self.d, "rounds": [{"date": "2025-01-01", "pre_money": 1, "investment": 1}]})


class Waterfall(unittest.TestCase):
    def go(self, exits, **kw):
        p = {"name": "A", "shares": 2e6, "invested": 5e6, "multiple": 1, **kw}
        return [x["payout"]["A"] for x in wf.run({"common": {"F": 8e6}, "preferred": [p], "exits": exits})["results"]]

    def test_non_participating(self):  # 20% holder with 5M preference is indifferent at 25M
        self.assertEqual(self.go([3e6, 10e6, 25e6, 50e6]), [3e6, 5e6, 5e6, 10e6])

    def test_participating(self):  # 5 + 20% of 5
        self.assertEqual(self.go([10e6], participating=True), [6e6])

    def test_capped(self):  # 40M: 5+7=12 limited to 10; 60M: converts for 12
        self.assertEqual(self.go([40e6, 60e6], participating=True, cap_multiple=2), [10e6, 12e6])

    def test_seniority(self):
        base = [{"name": "A", "shares": 1e6, "invested": 4e6, "seniority": 1}, {"name": "B", "shares": 1e6, "invested": 6e6, "seniority": 2}]
        r = wf.run({"common": {"F": 8e6}, "preferred": base, "exits": [8e6, 12e6]})["results"]
        self.assertEqual(r[0]["payout"], {"A": 2e6, "B": 6e6, "F": 0})
        self.assertEqual(r[1]["payout"], {"A": 4e6, "B": 6e6, "F": 2e6})
        base[1]["seniority"] = 1  # equal rank: 8M over 10M of claims
        r = wf.run({"common": {"F": 8e6}, "preferred": base, "exits": [8e6]})["results"][0]["payout"]
        self.assertAlmostEqual(r["A"], 3.2e6)
        self.assertAlmostEqual(r["B"], 4.8e6)

    def test_mixed_conversion(self):  # 45M: A converts for 39/9; B keeps 6M since 45/10 is less
        base = [{"name": "A", "shares": 1e6, "invested": 4e6}, {"name": "B", "shares": 1e6, "invested": 6e6}]
        r = wf.run({"common": {"F": 8e6}, "preferred": base, "exits": [45e6, 70e6]})["results"]
        self.assertEqual((r[0]["converts"], r[1]["converts"]), (["A"], ["A", "B"]))
        self.assertAlmostEqual(r[0]["payout"]["A"], 39e6 / 9, 1)

    def test_error(self):
        with self.assertRaises(ValueError):
            wf.run({"common": {}, "exits": [1]})


class Downturn(unittest.TestCase):
    def test_a16z(self):  # 2B/15; 40M burn for 10M ARR
        r = dn.run({"last_valuation": 2e9, "new_multiple": 15, "net_burn_period": 4e7, "net_new_arr_period": 1e7, "period_months": 12})
        self.assertEqual((r["target_arr"], r["burn_multiple"]), (133333333, 4))

    def test_required(self):  # burn 1M/mo, 24M cash, keep 12 => 12 months; 10M -> 20M; 12M/10M = 1.2x
        r = dn.run({"last_valuation": 2e8, "new_multiple": 10, "current_arr": 1e7, "cash": 2.4e7, "net_burn_period": 1.2e7, "period_months": 12})
        self.assertEqual((r["months_available"], r["required_burn_multiple_at_current_burn"]), (12, 1.2))
        self.assertAlmostEqual(r["required_monthly_growth"], 2 ** (1 / 12) - 1, 4)

    def test_rule_of_40_and_shrink(self):
        r = dn.run({"growth_rate": 0.5, "profit_margin": -0.3, "net_burn_period": 1, "net_new_arr_period": -1, "period_months": 1})
        self.assertEqual(r["rule_of_40_pct"], 20)
        self.assertIsNone(r["burn_multiple"])
        with self.assertRaises(ValueError):
            dn.run({})


class CashPlan(unittest.TestCase):
    d = {"cash": 50, "receipts": [90] * 4, "costs": [100] * 4}

    def test_shocks(self):
        r = cp.run({**self.d, "shocks": [{"name": "late", "client_share": 0.5, "delay_months": 2}, {"name": "lost", "client_share": 0.5, "lost_from_month": 2}]})
        self.assertEqual(r["base"]["month_end_balances"], [40, 30, 20, 10])
        self.assertEqual(r["shocks"]["late"]["month_end_balances"], [-5, -60, -70, -80])
        self.assertEqual(r["shocks"]["lost"]["month_end_balances"], [40, -15, -70, -125])
        self.assertEqual(r["shocks"]["lost"]["first_negative_month"], 2)

    def test_ladder(self):  # $5M, keep $1M, $500k each quarter = 8 rungs to month 24
        base = {"cash": 5e6, "liquid_floor": 1e6, "tranche": 5e5, "every_months": 3, "max_months": 24}
        x = cp.run({"ladder": base})["ladder"]
        self.assertEqual((len(x["tranches"]), x["tranches"][-1]["matures_in_months"], x["kept_liquid"]), (8, 24, 1e6))
        x = cp.run({"ladder": {**base, "max_months": 12}})["ladder"]
        self.assertEqual((len(x["tranches"]), x["kept_liquid"]), (4, 3e6))

    def test_errors(self):
        for bad in ({}, {**self.d, "costs": [1]}, {"ladder": {"cash": 1, "liquid_floor": 2, "tranche": 1, "every_months": 3, "max_months": 6}}):
            with self.assertRaises(ValueError):
                cp.run(bad)


class Payout(unittest.TestCase):
    def test_case(self):  # cash 2, free 1, locked 4, average stay .8
        f = po.run({"price_scenarios": {"low": 0.5, "base": 1}, "founders": [{"name": "S", "cash": 2e6, "free_stock": 1e6, "revested_stock": 3e6,
                    "top_up_stock": 1e6, "stay_probability_by_year": [1, 0.8, 0.6]}]})["founders"][0]
        self.assertEqual(f["headline_at_signing_price"], 7e6)
        self.assertAlmostEqual(f["probability_weighted"]["base"], 6.2e6, 2)
        self.assertAlmostEqual(f["probability_weighted"]["low"], 4.1e6, 2)
        self.assertEqual(f["if_leaves_before_first_vest"], {"low": 2.5e6, "base": 3e6})

    def test_error(self):
        with self.assertRaises(ValueError):
            po.run({"price_scenarios": {"b": 1}, "founders": [{"name": "x", "stay_probability_by_year": [0.5, 0.9]}]})


class Acquihire(unittest.TestCase):
    d = {"price_per_person": 200000, "accepted": 10, "maximum_price": 2000000, "debts": {"note": 100000}, "wind_down": 50000,
         "holders": {"F": 8, "I": 2}, "retention_pool": 1000000, "retention_years": 4}

    def test_full(self):
        r = aq.run(self.d)
        self.assertEqual((r["price"], r["left_for_shareholders_at_closing"], r["shareholders"]), (2e6, 1.85e6, {"F": 1.48e6, "I": 3.7e5}))
        self.assertEqual((r["retention_per_year"], r["total_cost_to_buyer"]), (250000, 3e6))

    def test_fewer_and_cap(self):
        r = aq.run({**self.d, "accepted": 7, "minimum_accepted": 8})
        self.assertEqual((r["price"], r["condition_met"], r["left_for_shareholders_at_closing"]), (1.4e6, False, 1.25e6))
        self.assertEqual(aq.run({**self.d, "accepted": 12})["price"], 2e6)

    def test_shortfall(self):
        r = aq.run({**self.d, "accepted": 0})
        self.assertEqual((r["shortfall_on_claims"], r["left_for_shareholders_at_closing"]), (150000, 0))


if __name__ == "__main__":
    unittest.main()
