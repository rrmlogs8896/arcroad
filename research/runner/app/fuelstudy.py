"""Pre-registered (docs/PREREG-fuelstudy.md): extra distance and petrol cost per crossing, per rider.

Same points as areascan-v1 (pipeline/ pairing, V10, HMDA box). Fuel inputs are the public cost
calculator's, so the site keeps one set. Output is a CANDIDATE; nothing is published until reviewed.
"""
from __future__ import annotations

import json
import resource
import sys
from datetime import datetime, timezone
from pathlib import Path

VERSION = "fuelstudy-v1"
VEHICLES = {"two_wheeler": 50.0, "car": 16.0}   # km a litre, as web/cost
PETROL_RS = 116.15                              # Rs a litre, Hyderabad, 16 Oct 2026, as web/cost
PRICE_DATE = "2026-10-16"
TRIPS_A_YEAR = 2 * 300
DRIVEN_MEDIAN_KM = 1.31                         # 10 driven passes, web/cost/baselines.json
CHECK_FACTOR = 3.0


def pct(v, q):
    v = sorted(v)
    if not v:
        return None
    k = (len(v) - 1) * q
    lo = int(k)
    hi = min(lo + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


def summary(extra_km):
    out = {"points": len(extra_km)}
    if not extra_km:
        return out
    qs = {"p25": 0.25, "median": 0.5, "p75": 0.75, "p90": 0.9}
    out["extra_km"] = {k: round(pct(extra_km, q), 3) for k, q in qs.items()}
    for veh, kmpl in VEHICLES.items():
        out[veh] = {k: {"rs_per_crossing": round(pct(extra_km, q) / kmpl * PETROL_RS, 2),
                        "rs_per_year": round(pct(extra_km, q) / kmpl * PETROL_RS * TRIPS_A_YEAR)}
                    for k, q in qs.items()}
    return out


def driven_check(median_km):
    if median_km is None:
        return {"passed": False, "reason": "no points"}
    ok = DRIVEN_MEDIAN_KM / CHECK_FACTOR <= median_km <= DRIVEN_MEDIAN_KM * CHECK_FACTOR
    return {"passed": ok, "model_median_km": round(median_km, 3), "driven_median_km": DRIVEN_MEDIAN_KM,
            "allowed_factor": CHECK_FACTOR}


def now():
    return datetime.now(timezone.utc).isoformat()  # noqa: UP017  (bridge tests run on 3.10)


def peak_mb():
    s = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    c = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    return {"self": round(s / 1024), "children": round(c / 1024)}


def run(log, repo: Path, work=Path("/tmp/fuelstudy")):
    sys.path.insert(0, str(repo))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from areascan import BUFFER_DEG, atlas, fetch

    from pipeline import pairing
    started = now()
    bbox = pairing.HMDA_BBOX
    b = BUFFER_DEG
    pbf, date = fetch((bbox[0] - b, bbox[1] - b, bbox[2] + b, bbox[3] + b), work, log)
    log(f"fuelstudy: extract dated {date}, parsing")
    g = pairing.load_network(str(pbf))
    sha = (repo / "COMMIT").read_text().strip() if (repo / "COMMIT").exists() else None
    res = pairing.run_pairing(g.ways, g.coords, config=pairing.V10, study_bbox=bbox,
                              osm_extract_date=date, sha=sha)
    routed = [r for r in res.records if r["detour_index"] is not None and not r["diff_component"]]
    for r in routed:
        r["extra_km"] = (r["network_m"] - r["straight_m"]) / 1000
    keep = [r for r in routed if r["extra_km"] >= 0]
    dropped = len(routed) - len(keep)
    log(f"fuelstudy: {len(keep):,} routed points ({dropped} negative dropped); per-area table")
    allpts = summary([r["extra_km"] for r in keep])
    rows = atlas(keep, g.places, (bbox[1] + bbox[3]) / 2)
    del g
    areas = []
    for a in rows:
        s = summary([p["extra_km"] for p in a.pop("_pts")])
        areas.append({"area": a["area"], "kind": a["kind"], **s})
    areas.sort(key=lambda x: -(x.get("extra_km") or {}).get("median", 0))
    pbf.unlink(missing_ok=True)
    out = {"job": VERSION, "prereg": "docs/PREREG-fuelstudy.md", "status": "CANDIDATE, NOT PUBLISHED",
           "started": started, "finished": now(), "osm_extract_date": date,
           "commit": sha, "study_bbox": list(bbox),
           "inputs": {"km_a_litre": VEHICLES, "petrol_rs": PETROL_RS, "price_date": PRICE_DATE,
                      "crossings_a_year": TRIPS_A_YEAR},
           "negative_dropped": dropped, "all_points": allpts,
           "driven_check": driven_check((allpts.get("extra_km") or {}).get("median")),
           "areas_total": len(areas), "areas": areas[:60], "peak_mb": peak_mb(),
           "source": "Map data (c) OpenStreetMap contributors, ODbL. Distance only; no counts of people."}
    return json.dumps(out, indent=1).encode()
