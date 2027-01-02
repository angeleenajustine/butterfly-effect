# Butterfly Effect

![tests](https://github.com/angeleenajustine/butterfly-effect/actions/workflows/tests.yml/badge.svg)

A financial alternate-reality simulator: how might a company's financial future change if it made a different decision?

**Status:** v0.2.0: forecast engine with expand, marketing and loan decisions. Branching timelines and a web interface are planned.

> Illustrative simulations on fictional companies. Not predictions.

## What it does today

- Forecasts a company's revenue, expenses, profit, cash and debt year by year.
- Applies business decisions to the forecast: expand the business, increase marketing, or take out a loan.
- Combines several decisions in one forecast.

## Example

Northstar Apparel, a fictional company, with and without a $150,000 expansion in 2026. Results for 2030:

| | No expansion | Expand in 2026 |
|---|---|---|
| Revenue | $3,526,387 | $3,753,633 |
| Profit | $1,484,337 | $1,631,583 |
| Cash | $6,373,169 | $6,837,846 |

## Run it

Requires Python 3.13. Commands are for Windows PowerShell.

```powershell
git clone https://github.com/angeleenajustine/butterfly-effect.git
cd butterfly-effect
py -3.13 -m venv .venv
.venv\Scripts\activate
python -m pip install pytest
python -m pytest
python -m backend.run_demo
```

## How the model works

- Baseline revenue and expenses each grow at a fixed yearly rate.
- Decision effects are added on top of the baseline each year.
- Profit = revenue − expenses
- Cash = last year's cash + profit + decision cash flows (investments, loan proceeds, repayments)

Decisions are stored as data, and each type is one registered function, so adding a new type does not change the engine. Full rules are in [docs/financial_assumptions.md](docs/financial_assumptions.md).

## Current limitations

- Cash is allowed to go negative. There is no insolvency logic.
- The company's starting debt carries no interest.
- No taxes, depreciation or working capital.

## Roadmap

- [x] v0.1: forecast engine
- [x] v0.2: decisions (expand, marketing, loan)
- [ ] v0.3: branching timelines and comparison
- [ ] v0.4: FastAPI backend and SQLite storage
- [ ] v0.5: React frontend
- [ ] v1.0: validation, documentation, release
- [ ] Later: Monte Carlo, sensitivity analysis, financial statements
