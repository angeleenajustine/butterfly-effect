from dataclasses import dataclass, field
from typing import Callable


@dataclass(frozen=True)
class Decision:
    type: str
    year: int
    params: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Effect:
    """What a decision changes in one year. Added on top of the baseline forecast."""
    revenue: float = 0.0    # extra revenue this year
    expenses: float = 0.0   # extra expenses this year
    cash: float = 0.0       # one-off cash in or out (investment, loan proceeds)
    debt: float = 0.0       # change in debt this year


DECISION_REGISTRY: dict[str, Callable[[Decision, int], Effect]] = {}


def register(decision_type: str):
    """Decorator: file a function in the registry under a decision type name."""
    def wrapper(func):
        DECISION_REGISTRY[decision_type] = func
        return func
    return wrapper


def get_effect(decision: Decision, year: int) -> Effect:
    if decision.type not in DECISION_REGISTRY:
        raise ValueError(f"Unknown decision type: {decision.type}")
    return DECISION_REGISTRY[decision.type](decision, year)

@register("expand")
def expand_effect(decision: Decision, year: int) -> Effect:
    if year < decision.year:
        return Effect()

    p = decision.params
    years_since_start = year - decision.year
    growth = p.get("revenue_growth", 0.0)

    extra_revenue = p["additional_revenue"] * (1 + growth) ** years_since_start
    cash = -p["initial_investment"] if year == decision.year else 0.0

    return Effect(revenue=extra_revenue, expenses=p["annual_cost"], cash=cash)

@register("marketing")
def marketing_effect(decision: Decision, year: int) -> Effect:
    if year < decision.year:
        return Effect()

    p = decision.params
    years_since_start = year - decision.year

    duration = p.get("duration_years")
    if duration is not None and years_since_start >= duration:
        return Effect()

    growth = p.get("revenue_growth", 0.0)
    extra_revenue = p["additional_revenue"] * (1 + growth) ** years_since_start

    return Effect(revenue=extra_revenue, expenses=p["annual_spend"])

@register("loan")
def loan_effect(decision: Decision, year: int) -> Effect:
    p = decision.params
    years_since_start = year - decision.year
    term = p["term_years"]

    if years_since_start < 0 or years_since_start >= term:
        return Effect()

    principal = p["principal"]
    repayment = principal / term
    opening_balance = principal - repayment * years_since_start
    interest = opening_balance * p["interest_rate"]
    proceeds = principal if years_since_start == 0 else 0.0

    return Effect(
        expenses=interest,
        cash=proceeds - repayment,
        debt=proceeds - repayment,
    )