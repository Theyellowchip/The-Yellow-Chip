#!/usr/bin/env python3
import argparse, json, os, pathlib, sys, math, textwrap, yaml

# Simple, transparent scoring rules per kind.
WEIGHTS = {
    "bluechip": {
        "mcap_usd": 0.30,
        "avg_daily_liquidity_usd": 0.25,
        "holders_count": 0.20,
        "age_years": 0.15,
        "drawdown_1y": 0.10,  # negative effect
    },
    "silicon": {
        "fp8_tflops": 0.35,
        "int8_tops": 0.20,
        "mem_gb": 0.20,
        "tdp_watts": 0.10,   # negative effect
        "price_usd": 0.15,   # negative effect
    },
    "snack": {
        "crunch_db": 0.30,
        "seasoning_intensity": 0.25,
        "brand_power": 0.25,
        "shareability": 0.20,
    }
}

# Heuristic normalization bounds (can be tuned)
BOUNDS = {
    "mcap_usd": (1e6, 3e12),
    "avg_daily_liquidity_usd": (1e4, 1e11),
    "holders_count": (100, 2e7),
    "age_years": (0, 20),
    "drawdown_1y": (-0.95, 0.20),

    "fp8_tflops": (1, 4000),
    "int8_tops": (1, 40000),
    "mem_gb": (4, 192),
    "tdp_watts": (20, 1000),
    "price_usd": (50, 60000),

    "crunch_db": (40, 90),
    "seasoning_intensity": (0, 10),
    "brand_power": (0, 10),
    "shareability": (0, 10),
}

def clamp01(x):
    return max(0.0, min(1.0, x))

def normalize(key, value, positive=True):
    lo, hi = BOUNDS[key]
    if not positive:
        # For negative signals: lower is better
        value = hi - (value - lo)
    # Map value linearly to 0..1
    return clamp01((value - lo) / (hi - lo))

def score_bluechip(s):
    vals = {}
    vals["mcap_usd"] = normalize("mcap_usd", s.get("mcap_usd", 0), True)
    vals["avg_daily_liquidity_usd"] = normalize("avg_daily_liquidity_usd", s.get("avg_daily_liquidity_usd", 0), True)
    vals["holders_count"] = normalize("holders_count", s.get("holders_count", 0), True)
    vals["age_years"] = normalize("age_years", s.get("age_years", 0), True)
    vals["drawdown_1y"] = normalize("drawdown_1y", s.get("drawdown_1y", 0), positive=False)
    return vals

def score_silicon(s):
    vals = {}
    vals["fp8_tflops"] = normalize("fp8_tflops", s.get("fp8_tflops", 0), True)
    vals["int8_tops"] = normalize("int8_tops", s.get("int8_tops", 0), True)
    vals["mem_gb"] = normalize("mem_gb", s.get("mem_gb", 0), True)
    vals["tdp_watts"] = normalize("tdp_watts", s.get("tdp_watts", 0), positive=False)
    vals["price_usd"] = normalize("price_usd", s.get("price_usd", 0), positive=False)
    return vals

def score_snack(s):
    vals = {}
    vals["crunch_db"] = normalize("crunch_db", s.get("crunch_db", 0), True)
    vals["seasoning_intensity"] = normalize("seasoning_intensity", s.get("seasoning_intensity", 0), True)
    vals["brand_power"] = normalize("brand_power", s.get("brand_power", 0), True)
    vals["shareability"] = normalize("shareability", s.get("shareability", 0), True)
    return vals

SCORERS = {
    "bluechip": score_bluechip,
    "silicon": score_silicon,
    "snack": score_snack,
}

def composite(kind, vals):
    weights = WEIGHTS[kind]
    total = 0.0
    for k, v in vals.items():
        total += weights.get(k, 0) * v
    return round(total * 100, 2)  # 0..100

def render_markdown(name, kind, notes, comp, by_signal):
    lines = [f"# YellowChip Scorecard — {name} ({kind})",
             "",
             f"**Composite Score:** **{comp}/100**",
             "",
             "## Signals"]
    for k, v in by_signal.items():
        lines.append(f"- **{k}**: {round(v*100,2)} / 100")
    if notes:
        lines += ["", "## Notes", notes]
    return "\n".join(lines) + "\n"

def main():
    p = argparse.ArgumentParser(description="YellowChip — unify blue chips, silicon chips, and snack chips into one scoring language.")
    p.add_argument("input", help="YAML file describing the chip")
    p.add_argument("--out", default="out/item", help="Output directory prefix (will be created)")
    args = p.parse_args()

    data = yaml.safe_load(open(args.input, "r"))
    kind = data["kind"]
    name = data["name"]
    notes = data.get("notes", "")
    signals = data.get("signals", {})

    if kind not in SCORERS:
        raise SystemExit(f"Unknown kind: {kind}")

    vals = SCORERS[kind](signals)
    comp = composite(kind, vals)

    outdir = pathlib.Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)

    out = {
        "kind": kind,
        "name": name,
        "signals": signals,
        "scores": {
            "composite": comp,
            "by_signal": vals
        },
        "notes": notes
    }

    with open(outdir / "score.json", "w") as f:
        json.dump(out, f, indent=2)

    with open(outdir / "scorecard.md", "w") as f:
        f.write(render_markdown(name, kind, notes, comp, vals))

    print(f"Wrote {outdir}/score.json and scorecard.md (composite={comp})")

if __name__ == "__main__":
    main()
