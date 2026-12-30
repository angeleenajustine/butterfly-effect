Cash is allowed to go negative. The model does not simulate insolvency or automatic borrowing.

## Expand-business decision
- The initial investment is paid from cash in the start year. It is not an expense, so it does not reduce profit.
- From the start year on, the decision adds extra revenue and a flat annual operating cost.
- Extra revenue grows by `revenue_growth` each year after the start year (default 0%). Operating cost does not grow.
- No tax or depreciation is modelled. Missing parameters raise an error; input validation comes in Phase 6.