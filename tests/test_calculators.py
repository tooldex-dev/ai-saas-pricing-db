import unittest

from calculators import (
    calc_cloudflare_pages,
    calc_langfuse,
    calc_make,
    calc_railway,
    calc_supabase,
    calc_vercel,
)


class TestPricingCalculators(unittest.TestCase):
    # --- Make ---
    def test_make_within_free_tier(self):
        res = calc_make(500)
        self.assertEqual(res["plan"], "Free")
        self.assertEqual(res["core_monthly_usd"], 0.0)

    def test_make_exact_free_boundary(self):
        res = calc_make(1000)
        self.assertEqual(res["plan"], "Free")
        self.assertEqual(res["core_monthly_usd"], 0.0)

    def test_make_over_free_annual_and_monthly(self):
        ann = calc_make(10001, annual_billing=True)
        mon = calc_make(10001, annual_billing=False)
        self.assertEqual(ann["core_monthly_usd"], 24.0)  # 2 units * $12
        self.assertEqual(mon["core_monthly_usd"], 32.0)  # 2 units * $16
        self.assertEqual(ann["pro_monthly_usd"], 36.0)   # 2 units * $18

    def test_make_invalid_negative(self):
        with self.assertRaises(ValueError):
            calc_make(-1)

    # --- Supabase ---
    def test_supabase_exact_free_boundary(self):
        res = calc_supabase(mau=50000, db_gb=0.5, projects=2)
        self.assertEqual(res["plan"], "Free")
        self.assertEqual(res["monthly_usd"], 0.0)

    def test_supabase_db_over_free_triggers_pro(self):
        res = calc_supabase(mau=1000, db_gb=0.6, projects=1)
        self.assertEqual(res["plan"], "Pro")
        self.assertEqual(res["monthly_usd"], 25.0)

    def test_supabase_overage_and_multi_project(self):
        res = calc_supabase(mau=150000, db_gb=18.0, projects=3)
        # Base: 25 + 2*10 = 45; DB over: 10*0.125 = 1.25; MAU over: 50000*0.00325 = 162.5
        self.assertEqual(res["plan"], "Pro")
        self.assertEqual(res["monthly_usd"], 208.75)

    # --- Vercel ---
    def test_vercel_hobby_non_commercial_boundary(self):
        res = calc_vercel(seats=1, egress_gb=100.0, commercial=False)
        self.assertEqual(res["plan"], "Hobby")
        self.assertEqual(res["monthly_usd"], 0.0)

    def test_vercel_commercial_forces_pro(self):
        res = calc_vercel(seats=1, egress_gb=10.0, commercial=True)
        self.assertEqual(res["plan"], "Pro")
        self.assertEqual(res["monthly_usd"], 20.0)

    def test_vercel_team_and_egress_overage(self):
        res = calc_vercel(seats=5, egress_gb=1500.0, commercial=True)
        # Seats: 100; Egress over 1000: 500 * 0.15 = 75
        self.assertEqual(res["monthly_usd"], 175.0)
        self.assertEqual(res["overage_usd"], 75.0)

    # --- Cloudflare Pages ---
    def test_cf_pages_free_boundary(self):
        res = calc_cloudflare_pages(monthly_builds=500, workers_paid=False)
        self.assertEqual(res["plan"], "Free")
        self.assertEqual(res["monthly_usd"], 0.0)

    def test_cf_pages_pro_with_workers(self):
        res = calc_cloudflare_pages(monthly_builds=501, workers_paid=True)
        self.assertEqual(res["plan"], "Pro")
        self.assertEqual(res["monthly_usd"], 25.0)

    # --- Railway ---
    def test_railway_hobby_floor(self):
        res = calc_railway(avg_vcpu=0.1, avg_ram_gb=0.2, egress_gb=0, seats=1)
        self.assertEqual(res["plan"], "Hobby")
        self.assertEqual(res["monthly_usd"], 5.0)

    def test_railway_pro_unlimited_seats_floor(self):
        res = calc_railway(avg_vcpu=0.25, avg_ram_gb=0.5, egress_gb=20, seats=8)
        self.assertEqual(res["plan"], "Pro")
        self.assertEqual(res["monthly_usd"], 20.0)

    def test_railway_pro_above_floor(self):
        res = calc_railway(avg_vcpu=1.0, avg_ram_gb=2.0, egress_gb=100, seats=3)
        # 20 + 20 + 5 = 45
        self.assertEqual(res["plan"], "Pro")
        self.assertEqual(res["monthly_usd"], 45.0)

    # --- Langfuse ---
    def test_langfuse_hobby_boundary(self):
        res = calc_langfuse(monthly_units=50000, seats=2)
        self.assertEqual(res["plan"], "Hobby")
        self.assertEqual(res["monthly_usd"], 0.0)

    def test_langfuse_team_seats_triggers_core(self):
        res = calc_langfuse(monthly_units=20000, seats=3)
        self.assertEqual(res["plan"], "Core")
        self.assertEqual(res["monthly_usd"], 29.0)

    def test_langfuse_tiered_overage_2m_units(self):
        res = calc_langfuse(monthly_units=2000000, seats=5, plan="Core")
        # Base 29 + 9*8 (72) + 10*7 (70) = 171.0
        self.assertEqual(res["monthly_usd"], 171.0)
        self.assertEqual(res["overage_usd"], 142.0)


if __name__ == "__main__":
    unittest.main()
