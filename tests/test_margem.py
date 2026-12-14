"""Tests for margem.py — run with: python3 -m unittest discover tests"""

import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from margem import compute_margin, format_result, main


class TestComputeMargin(unittest.TestCase):
    def test_basic_offer(self):
        r = compute_margin(setup=990, monthly=149, setup_hours=4,
                           monthly_hours=0.5, hourly_rate=60,
                           clients=20, churn=0.05)
        self.assertEqual(r.setup_cost, 240)
        self.assertEqual(r.monthly_cost, 30)
        self.assertEqual(r.setup_margin, 750)
        self.assertEqual(r.monthly_margin, 119)
        self.assertAlmostEqual(r.avg_lifetime_months, 20)
        self.assertAlmostEqual(r.ltv_margin, 750 + 119 * 20)
        self.assertEqual(r.recurring_revenue, 149 * 20)
        self.assertEqual(r.recurring_margin, 119 * 20)
        self.assertEqual(r.support_hours_per_month, 10)

    def test_negative_margin_is_reported_not_hidden(self):
        r = compute_margin(setup=100, monthly=10, setup_hours=10,
                           monthly_hours=2, hourly_rate=50,
                           clients=5, churn=0.1)
        self.assertLess(r.setup_margin, 0)
        self.assertLess(r.monthly_margin, 0)
        self.assertLess(r.ltv_margin, 0)

    def test_zero_churn_means_infinite_lifetime(self):
        r = compute_margin(setup=500, monthly=50, setup_hours=2,
                           monthly_hours=0.25, hourly_rate=40,
                           clients=10, churn=0)
        self.assertTrue(math.isinf(r.avg_lifetime_months))
        self.assertTrue(math.isinf(r.ltv_margin))
        self.assertIn("unrealistic", format_result(r, 10, 0))

    def test_full_churn_one_month_lifetime(self):
        r = compute_margin(setup=500, monthly=50, setup_hours=2,
                           monthly_hours=0.25, hourly_rate=40,
                           clients=10, churn=1)
        self.assertEqual(r.avg_lifetime_months, 1)

    def test_invalid_inputs_raise(self):
        base = dict(setup=990, monthly=149, setup_hours=4,
                    monthly_hours=0.5, hourly_rate=60, clients=20,
                    churn=0.05)
        for bad in ({"setup": -1}, {"clients": 0}, {"churn": 1.5},
                    {"churn": -0.1}, {"hourly_rate": -10}):
            with self.assertRaises(ValueError):
                compute_margin(**{**base, **bad})


class TestCLI(unittest.TestCase):
    def test_positional_and_named_forms_agree(self):
        import contextlib
        import io

        out_pos, out_named = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out_pos):
            self.assertEqual(main(["990", "149", "4", "0.5", "60",
                                   "20", "0.05"]), 0)
        with contextlib.redirect_stdout(out_named):
            self.assertEqual(main(["--setup", "990", "--monthly", "149",
                                   "--setup-hours", "4",
                                   "--monthly-hours", "0.5",
                                   "--hourly-rate", "60", "--clients", "20",
                                   "--churn", "0.05"]), 0)
        self.assertEqual(out_pos.getvalue(), out_named.getvalue())
        self.assertIn("LTV margin/client", out_pos.getvalue())


if __name__ == "__main__":
    unittest.main()
