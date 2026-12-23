"""Pure Python SaaS & AI Cost Calculators (2026 Verified USD Pricing).

Zero external dependencies, zero DOM coupling. Mirrors the verified pricing
formulas published on ToolDEX (https://tool-dex.com/).
"""

from __future__ import annotations

import math
from typing import Any, Dict


def calc_make(monthly_ops: int, annual_billing: bool = True) -> Dict[str, Any]:
    """Calculate Make Core & Pro monthly/annual USD cost.

    2026 tiers: Free <= 1,000 ops/mo; Core $12/mo (annual) or $16/mo (monthly) per 10,000 ops;
    Pro $18/mo (annual) or $28/mo (monthly) per 10,000 ops.
    """
    if monthly_ops < 0:
        raise ValueError("monthly_ops must be >= 0")
    if monthly_ops <= 1000:
        return {
            "plan": "Free",
            "core_monthly_usd": 0.0,
            "pro_monthly_usd": 0.0,
            "core_annual_usd": 0.0,
            "pro_annual_usd": 0.0,
        }
    units = max(1.0, math.ceil(monthly_ops / 10000))
    core_mo = units * (12.0 if annual_billing else 16.0)
    pro_mo = units * (18.0 if annual_billing else 28.0)
    return {
        "plan": "Core / Pro",
        "core_monthly_usd": round(core_mo, 2),
        "pro_monthly_usd": round(pro_mo, 2),
        "core_annual_usd": round(core_mo * 12, 2),
        "pro_annual_usd": round(pro_mo * 12, 2),
    }


def calc_supabase(mau: int, db_gb: float, projects: int = 1) -> Dict[str, Any]:
    """Calculate Supabase monthly USD cost and Free-tier eligibility.

    2026 tiers: Free <= 50,000 MAU, <= 0.5 GB DB, <= 2 projects.
    Pro: $25/mo base (includes 1 Micro project, 8 GB DB, 100,000 MAU),
    +$10/extra project, +$0.125/GB over 8 GB, +$0.00325/MAU over 100,000.
    """
    if mau < 0 or db_gb < 0 or projects < 1:
        raise ValueError("Invalid Supabase usage parameters")
    needs_pro = (db_gb > 0.5) or (mau > 50000) or (projects > 2)
    if not needs_pro:
        return {
            "plan": "Free",
            "monthly_usd": 0.0,
            "annual_usd": 0.0,
            "overage_usd": 0.0,
        }
    base = 25.0 + max(0, projects - 1) * 10.0
    overage = max(0.0, db_gb - 8.0) * 0.125 + max(0, mau - 100000) * 0.00325
    total = round(base + overage, 2)
    return {
        "plan": "Pro",
        "monthly_usd": total,
        "annual_usd": round(total * 12, 2),
        "overage_usd": round(overage, 2),
    }


def calc_vercel(seats: int, egress_gb: float, commercial: bool = True) -> Dict[str, Any]:
    """Calculate Vercel Hobby vs Pro monthly USD cost.

    2026 tiers: Hobby ($0) is strictly non-commercial, 1 seat, <= 100 GB egress.
    Pro: $20/seat/mo (includes 1,000 GB egress), then $0.15/GB over 1,000 GB.
    """
    if seats < 1 or egress_gb < 0:
        raise ValueError("Invalid Vercel usage parameters")
    needs_pro = commercial or (seats > 1) or (egress_gb > 100.0)
    if not needs_pro:
        return {
            "plan": "Hobby",
            "monthly_usd": 0.0,
            "annual_usd": 0.0,
            "seat_cost_usd": 0.0,
            "overage_usd": 0.0,
        }
    seat_cost = seats * 20.0
    overage = max(0.0, egress_gb - 1000.0) * 0.15
    total = round(seat_cost + overage, 2)
    return {
        "plan": "Pro",
        "monthly_usd": total,
        "annual_usd": round(total * 12, 2),
        "seat_cost_usd": round(seat_cost, 2),
        "overage_usd": round(overage, 2),
    }


def calc_cloudflare_pages(monthly_builds: int, workers_paid: bool = False) -> Dict[str, Any]:
    """Calculate Cloudflare Pages monthly USD cost (commercial use allowed on Free).

    2026 tiers: Free ($0, unlimited static bandwidth & seats, <= 500 builds/mo).
    > 500 builds/mo requires Pro ($20/mo); optional Workers Paid add-on (+$5/mo).
    """
    if monthly_builds < 0:
        raise ValueError("monthly_builds must be >= 0")
    base = 20.0 if monthly_builds > 500 else 0.0
    addon = 5.0 if workers_paid else 0.0
    total = round(base + addon, 2)
    return {
        "plan": "Pro" if monthly_builds > 500 else "Free",
        "monthly_usd": total,
        "annual_usd": round(total * 12, 2),
    }


def calc_railway(avg_vcpu: float, avg_ram_gb: float, egress_gb: float, seats: int = 1) -> Dict[str, Any]:
    """Calculate Railway Hobby vs Pro monthly USD cost.

    2026 metered rates: ~$20/vCPU-mo, ~$10/GB RAM-mo, $0.05/GB egress.
    Hobby floor: $5/mo (1 seat); Pro floor: $20/mo (unlimited seats).
    """
    if avg_vcpu < 0 or avg_ram_gb < 0 or egress_gb < 0 or seats < 1:
        raise ValueError("Invalid Railway usage parameters")
    usage = avg_vcpu * 20.0 + avg_ram_gb * 10.0 + egress_gb * 0.05
    is_pro = seats > 1
    floor = 20.0 if is_pro else 5.0
    total = round(max(floor, usage), 2)
    return {
        "plan": "Pro" if is_pro else "Hobby",
        "monthly_usd": total,
        "annual_usd": round(total * 12, 2),
        "raw_usage_usd": round(usage, 2),
        "floor_usd": floor,
    }


def calc_langfuse(monthly_units: int, seats: int = 1, plan: str = "auto") -> Dict[str, Any]:
    """Calculate Langfuse Cloud monthly USD cost (2026 verified tiered unit pricing).

    Hobby: $0 (<= 50,000 units/mo, <= 2 seats).
    Core: $29/mo (includes 100,000 units/mo, unlimited seats).
    Pro: $199/mo (includes 100,000 units/mo, unlimited seats).
    Overage above 100K units: $8 per 100K (100K-1M), $7 per 100K (1M-10M), $6 per 100K (>10M).
    """
    if monthly_units < 0 or seats < 1:
        raise ValueError("Invalid Langfuse usage parameters")
    if plan == "auto":
        if monthly_units <= 50000 and seats <= 2:
            chosen = "Hobby"
        else:
            chosen = "Core"
    else:
        chosen = plan

    if chosen == "Hobby":
        return {"plan": "Hobby", "monthly_usd": 0.0, "annual_usd": 0.0, "overage_usd": 0.0}

    base = 199.0 if chosen == "Pro" else 29.0
    over_units = max(0, monthly_units - 100000)
    # Tiered overage calculation
    t1 = min(over_units, 900000)  # 100K -> 1M
    t2 = min(max(0, over_units - 900000), 9000000)  # 1M -> 10M
    t3 = max(0, over_units - 9900000)  # > 10M
    overage = (t1 / 100000.0) * 8.0 + (t2 / 100000.0) * 7.0 + (t3 / 100000.0) * 6.0
    total = round(base + overage, 2)
    return {
        "plan": chosen,
        "monthly_usd": total,
        "annual_usd": round(total * 12, 2),
        "overage_usd": round(overage, 2),
    }
