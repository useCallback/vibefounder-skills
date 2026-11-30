import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(skill, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"calculators/{skill}/scripts/{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


tl = load("running-discovery-interviews", "transcript_lint")
fm = load("judging-product-market-fit", "fit_metrics")
bl = load("diagnosing-b2b-fit-level", "b2b_level")
pr = load("grading-demand-signals", "pull_rate")
al = load("narrowing-icp", "attribute_lift")
rs = load("ranking-customer-segments", "rank_segments")
ev = load("deciding-to-found", "founding_ev")
et = load("leaving-big-tech-to-found", "exit_trap")
pv = load("auditing-market-definitions", "pv_share")
tc = load("maintaining-company-thesis", "thesis_check")
ps = load("preselling-next-products", "presale")


class Transcript(unittest.TestCase):
    T = ("Ana: How do you close the books today?\nBen: Last month we paid an agency.\nAna: Tell me more.\n"
         "Ben: It took nine days\nof chasing.\nAna: Would you use Ledgerly? Do you like it?\nBen: Sure.")

    def test_flags(self):  # words: Ana 7+3+8=18; Ben 6+6+1=13; total 31
        r = tl.lint(self.T, "ana", ["Ledgerly"])
        self.assertEqual(r["turns"], 6)
        self.assertEqual(r["founder_word_share_pct"], 58)
        self.assertEqual(r["double_question_turns"], [5])
        self.assertEqual(r["hypothetical_or_feature_turns"], [5])
        self.assertEqual(r["yes_no_question_turns"], [5, 5])
        self.assertEqual(r["follow_up_probes"], 1)
        self.assertEqual(r["past_event_mentions_by_interviewee"], 2)
        self.assertEqual(r["product_first_named_at_pct_of_words"], 71)  # 22/31

    def test_errors(self):
        for bad in ("", "no speaker here"):
            with self.assertRaises(ValueError):
                tl.lint(bad, "A")
        with self.assertRaises(ValueError):
            tl.lint("A: hi", "B")


class Fit(unittest.TestCase):
    def test_nps(self):  # 2 promoters, 1 passive, 1 detractor => 25
        self.assertEqual(fm.nps([10, 9, 7, 3])["nps"], 25.0)

    def test_survey_boundary(self):
        self.assertTrue(fm.disappointed({"very": 4, "somewhat": 3, "not": 3})["meets_40_pct"])
        self.assertFalse(fm.disappointed({"very": 39, "somewhat": 61, "not": 0})["meets_40_pct"])

    def test_renewal_and_curve(self):
        self.assertEqual(fm.renewals([{"eligible": 20, "renewed": 17}])[0]["renewal_pct"], 85.0)
        self.assertTrue(fm.curve({"periods": [1, 2, 3, 4], "active_share": [.6, .4, .398, .396]})["flattening"])
        self.assertFalse(fm.curve({"periods": [1, 2, 3], "active_share": [.6, .5, .4]})["flattening"])
        self.assertFalse(fm.curve({"periods": [1, 2, 3], "active_share": [0.1, 0, 0]})["flattening"])

    def test_errors(self):
        for bad in ({}, {"x": 1}, {"nps_scores": [11]}, {"renewals": [{"eligible": 1, "renewed": 2}]}):
            with self.assertRaises(ValueError):
                fm.run(bad)


class Level(unittest.TestCase):
    def test_card_example(self):  # 12 customers, $900k ARR
        r = bl.run({"customers": 12, "arr": 900000, "months_at_level": 19, "net_burn": 600000, "net_new_arr": 300000,
                    "quarter_revenue": 225000, "prior_quarter_revenue": 180000, "prior_quarter_sales_marketing": 240000,
                    "start_arr": 600000, "expansion": 90000, "contraction": 20000, "churned": 40000, "gross_margin": .62})
        self.assertEqual(r["level"], "L2 developing")
        self.assertEqual(r["metrics"], {"burn_multiple": 2.0, "magic_number": 0.75, "nrr_pct": 105.0, "gross_margin_pct": 62.0})
        self.assertTrue(all(v.startswith("meets") for v in r["checks"].values()))
        self.assertEqual(r["stuck"], "past the stuck range")

    def test_mismatch_uses_lower(self):
        r = bl.run({"customers": 4, "arr": 2000000})
        self.assertEqual((r["level"], r["signals_agree"]), ("L1 nascent", False))
        self.assertEqual(bl.run({"customers": 2, "arr": 0})["level"], "below L1")

    def test_shrinking(self):
        self.assertNotIn("burn_multiple", bl.run({"customers": 6, "arr": 6e5, "net_burn": 1, "net_new_arr": -1})["metrics"])
        with self.assertRaises(ValueError):
            bl.run({"customers": 6, "arr": 6e5, "gross_margin": 62})


class Pull(unittest.TestCase):
    def test_counts(self):
        def e(p, c, conn=False, cost=()):
            return {"person": p, "code": c, "connected": conn, "cost": list(cost)}
        r = pr.run([e("a", "POLITE"), e("a", "PULL", cost=["money"]), e("b", "POLITE"), e("c", "REJECT"), e("d", "UNTESTED"), e("f", "PULL", True)])
        self.assertEqual(r["pull_rate_unconnected"], "1/3")
        self.assertEqual(r["costly_pull_events"], "1/2")
        self.assertEqual(r["connected_people"]["PULL"], 1)
        self.assertTrue(r["small_sample"])

    def test_wilson(self):  # by hand: centre .79361, half-width .15403
        self.assertEqual(pr.wilson(17, 20), (64.0, 94.8))

    def test_errors(self):
        for bad in ([], [{"person": "a", "code": "YES", "connected": False}], [{"person": "a", "code": "PULL"}]):
            with self.assertRaises(ValueError):
                pr.run(bad)


class Lift(unittest.TestCase):
    def test_lift(self):  # 3/4 vs 1/4 => 3.0, +50 points
        rows = [{"enthusiast": "yes", "b2b": v} for v in "yyyn"] + [{"enthusiast": "no", "b2b": v} for v in "ynnn"]
        r = next(x for x in al.run(rows) if x["value"] == "y")
        self.assertEqual((r["lift"], r["gap_pct_points"], r["small_sample"]), (3.0, 50.0, True))

    def test_zero_and_unknown(self):
        r = al.run([{"enthusiast": "yes", "x": "a"}, {"enthusiast": "no", "x": "b"}, {"enthusiast": "no", "x": ""}])
        self.assertEqual(next(x for x in r if x["value"] == "a")["lift"], "only enthusiasts")
        self.assertEqual(next(x for x in r if x["value"] == "b")["others"], "1/1")
        with self.assertRaises(ValueError):
            al.run([{"enthusiast": "yes", "x": "a"}])


class Segments(unittest.TestCase):
    def test_rank(self):
        r = rs.run({"min_customers": 5, "metrics": {"cac": "low", "ret": "high"}, "segments": [
            {"name": "A", "customers": 9, "cac": 1, "ret": .9}, {"name": "B", "customers": 9, "cac": 2, "ret": .9},
            {"name": "C", "customers": 9, "cac": 3, "ret": .1}, {"name": "D", "customers": 2, "cac": 0, "ret": 1}]})
        self.assertEqual([(x["segment"], x["rank_sum"]) for x in r["ranking"]], [("A", 2.5), ("B", 3.5), ("C", 6.0)])
        self.assertEqual(r["too_small_to_rank"], ["D"])
        self.assertFalse(r["top_is_stable"])  # without cac, A and B tie
        self.assertEqual(r["top_when_metric_removed"]["cac"], ["A", "B"])

    def test_missing_metric(self):
        r = rs.run({"metrics": {"x": "high", "y": "high"}, "segments": [{"name": "A", "customers": 5, "x": 1}, {"name": "B", "customers": 5, "x": 2, "y": 1}]})
        self.assertEqual((r["metrics_left_out"], r["top"]), (["y"], ["B"]))


class Found(unittest.TestCase):
    def test_illustration(self):  # $100M x 10% = $10M; 5 bps of $20B = $10M
        r = ev.run({"years": 5, "found": {"salary": 0, "outcomes": [{"exit": 1e8, "stake": .1, "p": .1}]},
                    "join": {"salary": 100000, "outcomes": [{"exit": 2e10, "stake": .0005, "p": .1}]}})
        self.assertEqual((r["found"]["ev"], r["join"]["ev"]), (1e6, 1.5e6))
        self.assertEqual(r["found_minus_join"], -500000)
        self.assertEqual(r["break_even_p_found"], 0.15)

    def test_preferences_and_limits(self):
        r = ev.run({"years": 1, "found": {"outcomes": [{"exit": 1e7, "stake": .5, "preferences": 2e7, "p": 1}]}, "join": {"salary": 1, "outcomes": []}})
        self.assertEqual(r["found"]["ev"], 0)
        self.assertIsNone(r["break_even_p_found"])
        with self.assertRaises(ValueError):
            ev.run({"years": 1, "found": {"outcomes": [{"exit": 1, "stake": .1, "p": .7}] * 2}, "join": {"outcomes": []}})


class Trap(unittest.TestCase):
    B = {"savings": 100000, "monthly_take_home": 10000, "monthly_spend": 10000, "monthly_spend_after_leaving": 6000, "monthly_flexible_income": 1000,
         "vesting": [{"date": "2027-02-15", "amount": 150000}, {"date": "2027-08-15", "amount": 100000}], "leave_dates": ["2027-02-15", "2027-01-01"]}

    def test_trap(self):
        r = et.run(self.B)
        self.assertEqual((r["unvested_to_savings"], r["trap_sign"], r["personal_runway_months_today"]), (2.5, True, 20.0))
        self.assertEqual([x["forgone"] for x in r["by_leave_date"]], [250000, 100000])

    def test_no_trap(self):
        self.assertFalse(et.run({**self.B, "monthly_spend": 7000})["trap_sign"])
        self.assertIsNone(et.run({**self.B, "monthly_flexible_income": 6000})["personal_runway_months_today"])
        with self.assertRaises(ValueError):
            et.run({**self.B, "savings": -1})


class PV(unittest.TestCase):
    def test_hand(self):
        self.assertAlmostEqual(pv.share(.1, .2, 0, .1, 1), 0.9166667, 6)  # perpetuity worth 10, year 1 worth .8333
        self.assertAlmostEqual(pv.share(.5, .1, 1, 0, 1), 0.9375, 6)  # 1/1.1, then 1.5 forever
        self.assertAlmostEqual(pv.share(.1, .2, 0, .1, 2), 1 - 1 / 12 - 1.1 / 14.4, 9)

    def test_error(self):
        with self.assertRaises(ValueError):
            pv.share(.1, .03, 5)


class Thesis(unittest.TestCase):
    def led(self, hist, key=True):
        return tc.run({"as_of": "2026-12-01", "bullets": [{"id": "B", "key": key, "history": [{"date": d, "confidence": c, "evidence": "e"} for d, c in hist]}]})

    def test_states(self):
        self.assertTrue(self.led([("2026-11-01", 70), ("2026-11-08", 60), ("2026-11-15", 50), ("2026-11-22", 40)])["open_pivot_review"])
        self.assertEqual(self.led([("2026-10-01", 60)])["bullets"][0]["state"], "STALE")
        self.assertEqual(self.led([("2026-10-17", 60)])["bullets"][0]["state"], "OK")  # exactly 45 days
        self.assertEqual(self.led([])["key_alerts"], ["B: UNTESTED"])
        self.assertEqual(self.led([], key=False)["key_alerts"], [])
        with self.assertRaises(ValueError):
            self.led([("2027-01-01", 5)])


class Presale(unittest.TestCase):
    def test_range(self):
        r = ps.run(17, 20, 100, 10)
        self.assertEqual(r["rate_pct"], {"low": 64.0, "observed": 85.0, "high": 94.8})
        self.assertEqual(r["yearly_revenue"]["observed"], 850)
        with self.assertRaises(ValueError):
            ps.run(3, 2, 1, 1)


if __name__ == "__main__":
    unittest.main()
