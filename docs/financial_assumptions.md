Cash is allowed to go negative. The model does not simulate insolvency or automatic borrowing.

## Expand-business decision
- The initial investment is paid from cash in the start year. It is not an expense, so it does not reduce profit.
- From the start year on, the decision adds extra revenue and a flat annual operating cost.
- Extra revenue grows by `revenue_growth` each year after the start year (default 0%). Operating cost does not grow.
- No tax or depreciation is modelled. Missing parameters raise an error; input validation comes in Phase 6.

## Marketing decision
- Adds a fixed annual spend (an expense, reducing profit) and extra revenue from the start year.
- Extra revenue grows by `revenue_growth` each year after the start year (default 0%). Spend does not grow.
- An optional `duration_years` limits the campaign: with a duration of N it applies for N years starting in the start year. Without one it runs to the end of the forecast.
- The uplift is a fixed dollar amount, not a percentage of baseline revenue. Percentage-based uplift is planned for a later version.

## Loan decision
- The principal is received as cash in the start year and added to debt.
- Interest is charged each year on the balance at the start of that year, and is an expense (reducing profit).
- The principal is repaid in equal yearly instalments at the end of each year, starting in the start year. Each repayment reduces cash and debt.
- The effect ends after `term_years` years. Interest rates are fixed for the whole term.
- Only debt created by a loan decision carries interest in the model. The company's existing starting debt is unchanged and carries no interest.

## How decisions combine with the forecast
- Decision effects are added to the baseline and do not compound with baseline growth.
- Decisions must start after the company's start year.