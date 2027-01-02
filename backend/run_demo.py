from backend.engine.decisions import Decision
from backend.engine.simulator import Company, Assumptions, simulate

company = Company("Northstar Apparel", 2025, 2_400_000, 1_600_000, 450_000, 200_000)
assumptions = Assumptions(revenue_growth=0.08, expense_growth=0.05, horizon_years=5)
expand = Decision("expand", 2026, {
    "initial_investment": 150_000,
    "annual_cost": 80_000,
    "additional_revenue": 180_000,
    "revenue_growth": 0.06,
})


def print_forecast(title, results):
    print(f"\n{title}")
    print(f"{'Year':<6}{'Revenue':>14}{'Expenses':>14}{'Profit':>14}{'Cash':>14}{'Debt':>14}")
    for r in results:
        print(f"{r.year:<6}{r.revenue:>14,.0f}{r.expenses:>14,.0f}{r.profit:>14,.0f}{r.cash:>14,.0f}{r.debt:>14,.0f}")


print_forecast("No expansion", simulate(company, assumptions))
print_forecast("Expand in 2026", simulate(company, assumptions, (expand,)))