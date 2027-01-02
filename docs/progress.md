# Progress log

## Session 4
- Changed revenue growth from 8% to 5%.
- Finding: Cutting revenue growth from 8% to 5% reduced 2030 revenue by $463,311 (13.14%) but profit by $463,312 (31.21%), because expenses were unchanged, so the full revenue loss came out of profit. Cash fell $1,281,639 (20.11%) to $5,091,530.
- Profit still grew every year with both rates at 5% because the $800K starting gap between revenue and expenses compounds at 5% a year.
- The growth assumption mattered more than starting cash: starting cash is identical in both runs and is only ~9% of 2030 cash, while the 3-point change in growth moved 2030 cash by about 2.8 times the starting balance.
- Next: session 5, update README and tag v0.1.0.

## Session 5
- Wrote README, tagged v0.1.0, published first GitHub Release.
- Next: session 6, add GitHub Actions tests workflow and badge, create milestones and issues.

## Session 6
- Added GitHub Actions test workflow and README badge.
- Created v1.0 and v1.1 milestones and opened Phase 2 issues.
- Next: session 7, Decision dataclass and registry.

## Session 7
- Added Decision and Effect dataclasses and a decision registry.
- Decisions are immutable data; each type is one registered function.
- Next: session 8, expand-business decision with hand-calculated tests.

## Session 8
- Added the expand-business decision with tests checked against hand calculations.
- Next: session 9, marketing decision.

## Session 9
- Added the marketing decision with a duration limit, tested against hand calculations.
- Marketing uplift is a fixed dollar amount for now; percentage uplift logged as a future issue.
- Next: session 10, loan decision.

## Session 10
- Added the loan decision (proceeds, interest on opening balance, equal principal repayments), tested against hand calculations.
- All three v1.0 decision types now exist but are not yet connected to simulate().
- Next: session 11, wire decisions into simulate(), update docs, tag v0.2.0.

## Session 11
- Connected decisions to simulate(). Effects are added to the baseline and do not compound with it.
- Decisions dated on or before the company's start year now raise an error.
- Finding: expanding in 2026 raises Northstar's 2030 cash by $464,677, from $6,373,169 to $6,837,846.
- Next: session 12, Timeline dataclass.