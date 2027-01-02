from dataclasses import dataclass
from backend.engine.decisions import Decision, get_effect

@dataclass(frozen=True)
class Company:
    name: str
    start_year: int
    revenue: float
    expenses: float
    cash: float
    debt: float

@dataclass(frozen=True)
class Assumptions:
    revenue_growth: float = 0.08
    expense_growth: float = 0.05
    horizon_years: int = 5

@dataclass(frozen=True)
class YearResult:
    year: int
    revenue: float
    expenses: float
    profit: float
    cash: float
    debt: float

def simulate(
    company: Company,
    assumptions: Assumptions,
    decisions: tuple[Decision, ...] = (),
) -> list[YearResult]:
    for d in decisions:
        if d.year <= company.start_year:
            raise ValueError(f"Decision year {d.year} must be after {company.start_year}")

    base_revenue, base_expenses = company.revenue, company.expenses
    cash, debt = company.cash, company.debt
    results = []
    for i in range(1, assumptions.horizon_years + 1):
        year = company.start_year + i
        base_revenue *= 1 + assumptions.revenue_growth
        base_expenses *= 1 + assumptions.expense_growth

        effects = [get_effect(d, year) for d in decisions]
        revenue = base_revenue + sum(e.revenue for e in effects)
        expenses = base_expenses + sum(e.expenses for e in effects)
        profit = revenue - expenses
        cash += profit + sum(e.cash for e in effects)
        debt += sum(e.debt for e in effects)

        results.append(YearResult(year, revenue, expenses, profit, cash, debt))
    return results