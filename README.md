<p align="center">
  <a href="https://vunokfertoas.github.io/dividend-calculator/">
    <img src="docs/assets/banner.svg" alt="Dividend Calculator" width="840">
  </a>
</p>

<a href="https://vunokfertoas.github.io/dividend-calculator/">⬆️ Open the Dividend Calculator website</a>

# Dividend Calculator — DRIP, Yield-on-Cost & Tax Estimates

> A small **dividend calculator** that projects dividend income with optional DRIP compounding, dividend growth and withholding tax.

## What it does
- Takes price, annual dividend, dividend growth, years, shares and tax rate.
- Reports ending share count, cumulative income and yield-on-cost.
- One dependency-free file; `--no-drip` disables reinvestment.

## Quick start
```bash
python -m dividend_calculator calc --price 100 --dividend 3.5 --growth 0.05 --years 10 --shares 200 --drip
```
*(use `--no-drip` to disable reinvestment, `--tax 0.15` for withholding)*

## FAQ
**What is a dividend calculator?** — A tool that projects dividend income over time, optionally reinvesting dividends (DRIP).
**What is yield-on-cost?** — Annual dividend divided by your original cost basis.
**Is this investment advice?** — No.

## Disclaimer
Educational and informational use only. Not investment advice.
