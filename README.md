# YellowChip 🟡🍟

> Blue chips, silicon chips, and snack chips — one repo to rate them all.

**YellowChip** is a playful-but-functional open project launched on **National Nachos Day (2025-11-06)**.
It unifies three worlds under a single open spec and CLI:

- **Blue-chip assets** (stocks/coins): stability, liquidity, reputation.
- **Silicon chips** (GPUs/NPUs): throughput, efficiency, memory, price/perf.
- **Snack chips** (nachos, tortillas): crunch, seasoning, brand power, shareability.

You give **YAML** describing any “chip.” YellowChip produces a normalized scorecard (JSON + Markdown) using transparent weights.
Ship it as a meme, use it as data, or extend it as a real dashboard.

---

## Quick start

```bash
# 1) Create and activate a venv (optional)
python -m venv .venv && source .venv/bin/activate

# 2) Install dependencies (only PyYAML)
pip install -r requirements.txt

# 3) Run on examples
python src/yellowchip/cli.py examples/nachos.yaml --out out/nachos
python src/yellowchip/cli.py examples/nvidia-h200.yaml --out out/h200
python src/yellowchip/cli.py examples/bluechip-aapl.yaml --out out/aapl
```

Outputs include `score.json` and `scorecard.md`.

---

## Why this exists (and why now)

- **Narrative bridge.** Everyone says “blue chip.” Nvidia sells **chips**. Today is **Nachos Day**. Let’s fuse them into one scoring language.
- **Meme with teeth.** It’s fun, but the spec is real: JSON Schema, reproducible scoring, and extendable weights.
- **Public-good repo.** Use the YellowChip score in dashboards, token pages, or “Is it blue chip?” bots.

---

## Spec TL;DR

- Input: `yaml` matching [`schemas/yellowchip.schema.json`](schemas/yellowchip.schema.json)
- Kinds: `bluechip | silicon | snack`
- Each kind has **signals**. Signals are normalized (0–1) and combined via weights.
- Output: `{
  "kind": "...",
  "name": "...",
  "signals": {...},
  "scores": { "composite": 0–100, "by_signal": {...} },
  "notes": "..."
}`

See the examples for templates.

---

## Web demo (static)

Open [`web/index.html`](web/index.html) to see a tiny client-side demo that renders YellowChip cards from embedded sample data.
Host it anywhere (GitHub Pages works).

---

## Roadmap

- [ ] More silicon metrics (FP8/INT8 perf, HBM capacity, TDP bins).
- [ ] Coin/stock adapters (pull live liquidity/holders via APIs).
- [ ] Snack marketplace sentiment (reviews, TikTok virality score).
- [ ] “Is it YellowChip?” badge for repos and token pages.
- [ ] Simple REST service (`/score`) with Dockerfile.

PRs welcome. Meme responsibly. 🫡

---

## License

MIT — see [LICENSE](LICENSE).
