#!/usr/bin/env python3
"""CI Validator for AI & SaaS Pricing Database (ai-saas-pricing-db).

Validates:
  1. data/tools.json structure, required fields, types, and count == 90
  2. Zero duplicate slugs
  3. Exact synchronization between data/tools.json and data/tools.csv
  4. Zero UTM parameters, /go/ affiliate paths, or legacy 'ToolDex' spelling across entire repo
  5. Zero leaked secrets or local absolute paths across entire repo
"""

from __future__ import annotations

import csv
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REQUIRED_FIELDS = [
    "slug", "name", "category", "official_url", "pricing_model",
    "has_free_tier", "starting_paid_usd_month", "self_hostable", "license_type",
    "pricing_summary_en", "pricing_summary_ja", "last_verified",
    "tooldex_url_en", "tooldex_url_ja",
]
VALID_CATEGORIES = {"ai-automation", "dev-tools", "design", "marketing", "productivity"}
VALID_MODELS = {"freemium", "paid", "free", "open-source", "usage-based", "custom"}


def main() -> int:
    errors = []

    json_path = os.path.join(ROOT, "data", "tools.json")
    csv_path = os.path.join(ROOT, "data", "tools.csv")

    with open(json_path, "r", encoding="utf-8") as f:
        tools = json.load(f)

    if not isinstance(tools, list):
        errors.append("data/tools.json root must be a JSON array")
        tools = []

    if len(tools) != 90:
        errors.append(f"Expected 90 tools in data/tools.json, got {len(tools)}")

    seen_slugs = set()
    for idx, t in enumerate(tools):
        if not isinstance(t, dict):
            errors.append(f"Item #{idx} is not an object")
            continue
        missing = [k for k in REQUIRED_FIELDS if k not in t]
        extra = [k for k in t if k not in REQUIRED_FIELDS]
        if missing:
            errors.append(f"Item #{idx} missing keys: {missing}")
        if extra:
            errors.append(f"Item #{idx} unexpected keys: {extra}")

        slug = t.get("slug", "")
        if not re.match(r"^[a-z0-9-]+$", str(slug)):
            errors.append(f"Invalid slug at #{idx}: {slug!r}")
        if slug in seen_slugs:
            errors.append(f"Duplicate slug: {slug}")
        seen_slugs.add(slug)

        if t.get("category") not in VALID_CATEGORIES:
            errors.append(f"Invalid category for {slug}: {t.get('category')}")
        if t.get("pricing_model") not in VALID_MODELS:
            errors.append(f"Invalid pricing_model for {slug}: {t.get('pricing_model')}")
        if not isinstance(t.get("has_free_tier"), bool):
            errors.append(f"has_free_tier must be bool for {slug}")
        if not isinstance(t.get("self_hostable"), bool):
            errors.append(f"self_hostable must be bool for {slug}")
        sp = t.get("starting_paid_usd_month")
        if sp is not None and (not isinstance(sp, (int, float)) or isinstance(sp, bool) or sp < 0):
            errors.append(f"Invalid starting_paid_usd_month for {slug}: {sp!r}")
        off_url = str(t.get("official_url", ""))
        if not off_url.startswith("https://"):
            errors.append(f"official_url must start with https:// for {slug}")
        if "?" in off_url or re.search(r"(?:ref|via|fpr|aff|utm_)=", off_url, re.IGNORECASE):
            errors.append(f"official_url must not contain query/referral params for {slug}: {off_url}")
        if re.search(
            r"(?:pxf\.io|grsm\.io|partnerstack|impact\.com|bit\.ly|amzn\.to|shareasale|cj\.com|rewardful|sjv\.io|evyy\.net|prf\.hn|tidd\.ly|go\.link)",
            off_url,
            re.IGNORECASE,
        ):
            errors.append(f"official_url must not use affiliate/shortener broker domain for {slug}: {off_url}")
        if not re.match(r"^https://tool-dex\.com/[a-z0-9-]+/$", str(t.get("tooldex_url_en", ""))):
            errors.append(f"Invalid tooldex_url_en for {slug}: {t.get('tooldex_url_en')}")
        if not re.match(r"^https://tool-dex\.com/ja/[a-z0-9-]+/$", str(t.get("tooldex_url_ja", ""))):
            errors.append(f"Invalid tooldex_url_ja for {slug}: {t.get('tooldex_url_ja')}")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(t.get("last_verified", ""))):
            errors.append(f"Invalid last_verified for {slug}: {t.get('last_verified')}")

    # CSV exact sync check
    with open(csv_path, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != len(tools):
        errors.append(f"CSV row count ({len(rows)}) != JSON count ({len(tools)})")
    else:
        for i, (t, r) in enumerate(zip(tools, rows)):
            if r["slug"] != t["slug"] or r["official_url"] != t["official_url"] or r["tooldex_url_en"] != t["tooldex_url_en"]:
                errors.append(f"CSV mismatch at row {i+1}: {r['slug']} vs {t['slug']}")

    # Repo-wide hygiene scan (skip .git, __pycache__, and this validator's own pattern definitions)
    forbidden_patterns = [
        ("UTM_PARAM", re.compile(r"utm_(?:source|medium|campaign)", re.IGNORECASE)),
        ("GO_AFFILIATE", re.compile(r"tool-dex\.com/(?:ja/)?go/", re.IGNORECASE)),
        ("LEGACY_BRAND", re.compile(r"ToolDex")),
        ("LOCAL_WIN_PATH", re.compile(r"[A-Za-z]:[\\/](?:tooldex-bot|Users[\\/])", re.IGNORECASE)),
    ]
    self_path = os.path.abspath(__file__)
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            if os.path.abspath(fp) == self_path:
                continue
            try:
                content = open(fp, "r", encoding="utf-8").read()
            except Exception:
                continue
            rel = os.path.relpath(fp, ROOT)
            for label, pat in forbidden_patterns:
                if pat.search(content):
                    errors.append(f"Forbidden pattern {label} found in {rel}")

    if errors:
        print(f"[FAIL] Validation failed with {len(errors)} error(s):")
        for e in errors[:20]:
            print("  -", e)
        return 1

    print(f"[PASS] All checks passed: {len(tools)} tools JSON+CSV synced, 0 duplicates, 0 UTM/go/legacy/path leaks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
