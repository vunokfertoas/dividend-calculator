<p align="center">
  <a href="https://vunokfertoas.github.io/dividend-calculator/">
    <img src="docs/assets/banner.svg" alt="Dividend Calculator" width="840">
  </a>
</p>

<a href="https://vunokfertoas.github.io/dividend-calculator/">⬆️ Open the Dividend Calculator website</a>
<p align="center">
<img src="https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
<img src="https://img.shields.io/badge/deps-stdlib%20only-0f766e" alt="Deps">
</p>

<h1 align="center">Dividend Calculator</h1>

<p align="center"><em>Dividend calculator — DRIP, yield-on-cost and tax estimates.</em></p>

---

## What it does

- Cumulative income and ending share count with DRIP
- Yield-on-cost and dividend growth
- `--no-drip` and `--tax` options

## Quick start

```bash
git clone https://github.com/vunokfertoas/dividend-calculator
cd dividend-calculator
python -m dividend_calculator calc --price 100 --dividend 3.5 --growth 0.05 --years 10 --shares 200
```

Sample output:

```text
→ {"shares_end": 291.02, "income_total": 10577.73, "yield_on_cost": 2.6}
```

## Commands

| Command | What it does |
|---|---|
| `calc --price P --dividend D [--growth G] [--years N] [--shares S] [--tax T] [--no-drip]` | dividend projection |

## FAQ

**What is a dividend calculator?** — A tool that projects dividend income over time, optionally reinvesting dividends (DRIP).

**What is yield-on-cost?** — Annual dividend divided by your original cost basis.

**Is this investment advice?** — No — educational use only.

## Disclaimer

Educational and informational use only. Not investment advice.

## Citation

```bibtex
@software{dividend-calculator,
  title = {Dividend Calculator},
  author = {vunokfertoas},
  year = {2026},
  url = {https://github.com/vunokfertoas/dividend-calculator}
}
```

Architecture: `core.py` (pure stdlib) → `__main__.py` (CLI) → `data/` (bundled CSV) → `docs/` (GitHub Pages landing).

Code: https://github.com/vunokfertoas/dividend-calculator

## Markets & indices

Use it on dividend payers in the S&P 500, Nasdaq-100 and Dow Jones Industrial Average, or on high-yield names from the Hang Seng Index and FTSE 100.

<!-- Last updated: 2026-12-18 -->
