import importlib.util
import pathlib
import re
import sqlite3
import unittest
from datetime import date, timedelta

PACK = pathlib.Path(__file__).resolve().parents[1] / "calculators"


def load(skill, name):
    spec = importlib.util.spec_from_file_location("gp_" + name, PACK / skill / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dp = load("plotting-user-activity", "dotplot")
gr = load("setting-growth-targets", "growth")
rm = load("building-revenue-models", "revenue_model")
pb = load("testing-growth-channels", "payback")
lp = load("designing-growth-loops", "loop")
mc = load("expanding-to-new-markets", "market_cash")
vp = load("pricing-b2b-deals", "value_price")
cf = load("matching-price-to-sales-channel", "channel_fit")
pa = load("auditing-pricing-performance", "price_audit")
um = load("choosing-ai-pricing", "usage_margin")
uc = load("modeling-unit-costs", "unit_cost")
bt = load("designing-pricing-tiers", "backtest")
ge = load("deciding-when-to-charge", "generosity")
ss = load("reviewing-growth-roadmaps", "sample_size")


class DotPlot(unittest.TestCase):
    end = date(2026, 1, 14)

    def setUp(self):
        d = date(2026, 1, 1)
        rows = [("a", d, "X"), ("a", d, "X"), ("b", d + timedelta(2), "X"), ("b", d + timedelta(4), "X"),
                ("c", date(2026, 1, 13), "Y"), ("z", date(2026, 2, 1), "Y")]
        self.s = dp.summarize(rows, self.end)

    def test_stats(self):
        self.assertEqual([x["user"] for x in self.s], ["a", "b", "c"])  # z is after end
        self.assertEqual((self.s[0]["active_days"], self.s[0]["age_days"], self.s[0]["quiet_days"]), (1, 14, 13))
        self.assertEqual(dp.one_and_done(self.s), (1, 2))  # c observed only 2 days

    def test_grid(self):
        g = dp.grid(self.s, self.end, 14)
        self.assertIn("|  @.#.........|", g[1])
        self.assertTrue(g[0].startswith("U0001"))

    def test_accounts(self):
        r = {x["account"]: x for x in dp.accounts(self.s, {"X": 10, "Q": 5}, self.end)}
        self.assertEqual((r["X"]["ever_active"], r["X"]["seats"], r["Q"]["ever_active"]), (2, 10, 0))
        self.assertAlmostEqual(r["X"]["best_days_per_week"], 2 / 12 * 7)


class Growth(unittest.TestCase):
    def test_rate(self):
        self.assertAlmostEqual(gr.weekly_rate(100, 200, 1), 1.0)
        self.assertAlmostEqual(gr.weekly_rate(500, 5000, 8), 0.33352, 4)  # 10^(1/8)
        with self.assertRaises(ValueError):
            gr.weekly_rate(0, 10, 4)

    def test_convert(self):
        self.assertAlmostEqual(gr.convert(weekly=0.05)[2], 12.64, 2)
        self.assertAlmostEqual(gr.convert(weekly=0.01)[2], 1.68, 2)
        self.assertAlmostEqual(gr.convert(monthly=0.15)[2], 5.35, 2)
        self.assertEqual(gr.history([0, 5, 10]), [None, 1.0])


class Revenue(unittest.TestCase):
    d = {"start_customers": 0, "monthly_churn": 0.05, "price": 30, "months": 2,
         "channels": [{"name": "a", "leads": 100, "rates": [0.5, 0.2]}]}

    def test_path(self):  # 10 new a month; 10; 10*.95+10
        self.assertEqual(rm.simulate(self.d), [0, 10, 19.5])
        self.assertAlmostEqual(rm.plateau(self.d), 200)
        self.assertEqual(rm.month_to_90(self.d), 45)  # 0.95^45 is the first power below 0.1

    def test_lag_and_levers(self):
        e = {**self.d, "channels": [{**self.d["channels"][0], "lag_months": 1}]}
        self.assertEqual(rm.simulate(e), [0, 0, 10])
        base, rows = rm.tornado(self.d)
        self.assertAlmostEqual(base, 585)
        self.assertAlmostEqual(dict(rows)["price +10%"], 58.5)

    def test_bad(self):
        with self.assertRaises(ValueError):
            rm.check({**self.d, "monthly_churn": 5})


class Payback(unittest.TestCase):
    def test_cheung(self):  # CAC 200, 100 in month one: 100 hole
        r = pb.analyze({"name": "s", "spend": 2000, "customers": 10, "net_receipts": [100, 50, 50], "buy_per_month": 1})
        self.assertEqual((r["cac"], r["payback_month"], r["net_by_month"][0]), (200, 3, -100))
        # cash: -200 -> -100; -300 -> -150; -350 -> -150
        self.assertEqual((r["program_low"], r["program_end"]), (-350, -150))

    def test_none(self):
        self.assertIsNone(pb.analyze({"name": "s", "spend": 10, "customers": 0, "net_receipts": [1]})["cac"])
        self.assertIsNone(pb.analyze({"name": "s", "spend": 10, "customers": 1, "net_receipts": [1]})["payback_month"])


class Loop(unittest.TestCase):
    def test_k(self):  # Schultz: 100 x 10% x 50% x 10% = 0.5; 20% gives 1.0
        s = [{"name": n, "value": v} for n, v in (("i", 100), ("c", .1), ("s", .5), ("r", .1))]
        self.assertAlmostEqual(lp.k_factor(s), 0.5)
        self.assertAlmostEqual(lp.needed(s, 1.0)[3][2], 0.2)

    def test_sim(self):
        self.assertEqual(lp.simulate(100, 0.5, 0.8, 1)[1], (50, 130, 150))


class Markets(unittest.TestCase):
    d = {"launch_cost": 100, "monthly_contribution": [-20, 10, 60], "markets": 2, "every_months": 1, "horizon": 6}

    def test_single(self):  # -100 -20 +10 +60 +60 = 10 in month 4
        self.assertEqual(mc.one_market(self.d), 4)

    def test_portfolio(self):  # m1 -120; m2 -220 then +10 -20 = -230
        self.assertEqual(mc.portfolio(self.d)[:2], (-230, 2))
        self.assertEqual(mc.portfolio(self.d, 1.0)[0], -470)  # -240; -440; +10 -40

    def test_bad(self):
        with self.assertRaises(ValueError):
            mc.check({**self.d, "every_months": 6})


class ValuePrice(unittest.TestCase):
    def test_band(self):
        t, b, f = vp.band({"lines": [{"name": "a", "low": 1, "base": 2e6, "high": 3e6}], "shares": [0.25, 0.5],
                           "annual_variable_cost": 30, "min_gross_margin": 0.7})
        self.assertEqual((t["base"], b[0.25]["base"], b[0.5]["base"]), (2e6, 5e5, 1e6))
        self.assertAlmostEqual(f, 100)

    def test_log(self):
        rows = [{"price": "10", "outcome": o, "reaction": "fair"} for o in ("won", "won", "lost_price", "lost_other", "open")]
        r = vp.log(rows)[0]
        self.assertEqual((r["quoted"], r["closed"], r["won"], r["price_loss"], r["revenue_per_closed"]), (5, 4, 2, 0.25, 5))
        with self.assertRaises(ValueError):
            vp.log([{"price": "1", "outcome": "lost"}])


class ChannelFit(unittest.TestCase):
    def test_fit(self):
        r = cf.fit(1000, 800, 0.8, rep_comp=100000)
        self.assertEqual((r["customers_for_target"], r["deals_per_rep_year"]), (100000, 500))
        self.assertAlmostEqual(r["payback_months"], 12)
        self.assertEqual(cf.fit(25000, 1, 1, rep_comp=100000)["deals_per_rep_year"], 20)
        self.assertIn("between", cf.band(15000))


class PriceAudit(unittest.TestCase):
    def test_audit(self):
        def mk(d, p, o="won"):
            return {"deal": d, "segment": "s", "list": "100", "paid": p, "outcome": o, "cycle_days": "30"}
        r = pa.audit([mk("a", "90"), mk("b", "80"), mk("c", "40"), mk("d", "", "lost"), mk("e", "", "open")])[0]
        self.assertEqual((r["won"], r["closed"], r["over_half"]), (3, 4, 1))
        self.assertAlmostEqual(r["realization"], 0.7)
        self.assertEqual([o[0] for o in r["outliers"]], ["c"])
        with self.assertRaises(ValueError):
            pa.audit([mk("a", "1", "maybe")])
        with self.assertRaises(ValueError):
            pa.audit([mk("a", "")])  # a won deal needs a paid price


class UsageMargin(unittest.TestCase):
    plan = {"base": 50, "included": 100, "overage": 0.1, "cap": None}

    def test_customer(self):  # 50 + 100*.1 = 60; cost 200*.2+5 = 45
        self.assertEqual(um.customer(200, self.plan, 0.2, 5), (60, 15))
        self.assertEqual(um.customer(1000, {**self.plan, "cap": 200}, 0.2, 5), (60, 15))

    def test_stress(self):
        r = um.stress({"plan": {"base": 10}, "cost_per_unit": 1, "usage": [5, 20]}, 1)
        self.assertEqual((r["revenue"], r["margin"], r["losing"], r["worst"]), (20, -5, 1, -10))

    def test_guess_distribution(self):
        u = sorted(um.usage({"median": 100, "p95": 1000, "n": 20000, "seed": 3}))
        self.assertTrue(90 < u[10000] < 110 and 900 < u[19000] < 1100)


class UnitCost(unittest.TestCase):
    d = {"price": 164, "lines": [{"name": "r", "cost": 60}], "human_minutes": 20, "rework_rate": 0.1, "loaded_hourly": 60,
         "target_margin": 0.6, "fixed_monthly": 8200, "units": {"low": 50, "base": 100}, "cash": 4100}

    def test_sheet(self):  # 60 + 20*1.1*60/60 = 82
        r = uc.sheet(self.d)
        self.assertAlmostEqual(r["total"], 82)
        self.assertAlmostEqual(r["gm"], 0.5)
        self.assertAlmostEqual(r["price_needed"], 205)
        self.assertAlmostEqual(r["breakeven_units"], 100)
        self.assertAlmostEqual(r["months"]["low"][0], -4100)
        self.assertAlmostEqual(r["months"]["low"][1], 365 / 12)

    def test_loss_per_unit(self):
        self.assertIsNone(uc.sheet({**self.d, "price": 50})["breakeven_units"])


class Backtest(unittest.TestCase):
    plans = [{"name": "S", "base": 10, "included": 100, "overage": 0.1, "max_units": 200}, {"name": "L", "base": 30, "included": 1000, "overage": 0}]

    def test_assign(self):
        r = bt.backtest([{"customer": "a", "units": "150", "current_bill": "15"}, {"customer": "b", "units": "900", "current_bill": "20"},
                         {"customer": "c", "units": "0", "current_bill": "0"}], self.plans)
        self.assertEqual([(x["plan"], x["new"], x["shock"]) for x in r], [("S", 15, False), ("L", 30, True), ("S", 10, True)])

    def test_no_fit(self):
        self.assertIsNone(bt.backtest([{"customer": "a", "units": "500", "current_bill": "5"}], self.plans[:1])[0]["new"])


class Generosity(unittest.TestCase):
    def test_graham(self):  # the essay's figures: about 15 weeks, about 160k and 214k after two years
        self.assertAlmostEqual(ge.delay_weeks(0.5, 0.05), 14.2, 1)
        self.assertAlmostEqual(1.05 ** 104, 159.8, 0)
        self.assertAlmostEqual(0.5 * 1.06 ** 104, 214.3, 0)
        self.assertAlmostEqual(0.5 * 1.06 ** ge.crossover_weeks(0.5, 0.05, 0.06) / 1.05 ** ge.crossover_weeks(0.5, 0.05, 0.06), 1)
        self.assertIsNone(ge.crossover_weeks(0.5, 0.05, 0.05))

    def test_cash(self):
        self.assertEqual(ge.lowest_cash(100, 50, 25, 1.0, 1), (100, 0))  # 25*2-50 = no change
        self.assertEqual(ge.lowest_cash(100, 60, 25, 0.0, 2), (30, 2))


class SampleSize(unittest.TestCase):
    def test_known(self):  # 10% vs 12%, 80% power, 5%: about 3,841 per arm
        self.assertAlmostEqual(ss.per_arm(0.10, 0.2), 3841, delta=2)

    def test_rank(self):
        r = ss.rank([{"name": "new", "weekly_entrants": 1, "from": 0, "to": 1, "margin": 1, "cost": 0, "confidence": 1, "weeks": 1},
                     {"name": "fix", "weekly_entrants": 100, "from": 0.09, "to": 0.18, "margin": 10, "cost": 100, "confidence": 0.5, "weeks": 10}])
        self.assertEqual(r[0][0], "fix")
        self.assertAlmostEqual(r[0][1], 350)


class Sql(unittest.TestCase):
    def setUp(self):
        text = (PACK / "defining-startup-metrics" / "assets" / "metrics.sql").read_text(encoding="utf-8")
        self.q = {m[0]: m[1] for m in re.findall(r"-- name: (\w+)\n(.*?;)", text, re.S)}
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
        create table payments(id,currency,amount,paid_on); create table refunds(payment_id,amount,refunded_on);
        create table invoices(id,currency,amount,due_on,paid_on,voided); create table fx(currency,rate);
        create table subscriptions(id,customer_id,product,mrr,currency,started_on,ended_on);
        insert into payments values (1,'usd',100,'2026-01-05'),(2,'eur',50,'2026-01-31'),(3,'usd',70,'2026-02-01');
        insert into refunds values (1,30,'2026-01-20'),(1,10,'2026-02-02');
        insert into invoices values (1,'usd',10,'2026-01-01',NULL,0),(2,'usd',20,'2026-03-01',NULL,0),
          (3,'usd',5,'2026-01-01','2026-01-02',0),(4,'usd',9,'2026-01-01',NULL,1);
        insert into fx values ('usd',1),('eur',1.1);
        insert into subscriptions values (1,1,'p',10,'usd','2025-12-01',NULL),(2,2,'p',20,'eur','2025-12-01','2026-01-10'),
          (3,3,'p',30,'usd','2026-01-05','2026-01-20'),(4,4,'p',40,'usd','2025-11-01','2025-12-15'),(5,5,'p',5,'gbp','2026-05-01',NULL);""")

    def run_q(self, n, **k):
        return self.db.execute(self.q[n], k).fetchall()

    def test_all(self):
        jan = {"from": "2026-01-01", "to": "2026-02-01"}
        self.assertEqual(self.run_q("net_revenue", **jan), [("eur", 50), ("usd", 70)])
        self.assertEqual(self.run_q("period_churn", **jan), [("p", 2, 1, 0.5)])  # 3 started inside, 4 ended before
        self.assertEqual(self.run_q("mrr", as_of="2026-01-06"), [(62.0,)])  # 10 + 22 + 30
        self.assertEqual(self.run_q("overdue_invoices", as_of="2026-02-01"), [("usd", 1, 10)])
        self.assertEqual(self.run_q("missing_fx"), [("gbp",)])


if __name__ == "__main__":
    unittest.main()
