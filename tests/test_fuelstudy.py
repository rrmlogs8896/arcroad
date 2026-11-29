"""fuelstudy-v1 arithmetic matches the public cost calculator's inputs (docs/PREREG-fuelstudy.md)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "research" / "runner" / "app"))
import fuelstudy  # noqa: E402


def test_inputs_match_cost_calculator():
    html = (ROOT / "web" / "cost" / "index.html").read_text(encoding="utf-8")
    assert f"petrol ₹{fuelstudy.PETROL_RS}/L" in html
    ecos = {int(x) for x in re.findall(r'petrol",\s+eco: (\d+), price: 116.15', html)}
    assert {int(v) for v in fuelstudy.VEHICLES.values()} <= ecos


def test_driven_median_matches_baselines():
    passes = json.loads((ROOT / "web" / "cost" / "baselines.json").read_text())["passes"]
    km = sorted(p["extra_km"] for p in passes)
    n = len(km)
    med = km[n // 2] if n % 2 else (km[n // 2 - 1] + km[n // 2]) / 2
    assert round(med, 2) == fuelstudy.DRIVEN_MEDIAN_KM


def test_summary_rupees():
    s = fuelstudy.summary([1.0, 1.0, 1.0])
    assert s["extra_km"]["median"] == 1.0
    assert s["two_wheeler"]["median"]["rs_per_crossing"] == round(1 / 50 * 116.15, 2)
    assert s["car"]["median"]["rs_per_year"] == round(1 / 16 * 116.15 * 600)


def test_driven_check_bounds():
    assert fuelstudy.driven_check(1.31)["passed"]
    assert not fuelstudy.driven_check(5.0)["passed"]
    assert not fuelstudy.driven_check(None)["passed"]
