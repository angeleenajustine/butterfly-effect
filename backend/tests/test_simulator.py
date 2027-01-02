import pytest

from backend.engine.simulator import Company, Assumptions, simulate
from backend.engine.decisions import Decision

def test_zero_growth_cash_accumulates_flat_profit():
    c = Company("Test", 2025, revenue=1000, expenses=600, cash=450, debt=0)
    a = Assumptions(revenue_growth=0, expense_growth=0, horizon_years=3)
    results = simulate(c, a)
    assert results[-1].cash == 450 + 3 * 400
    
def test_positive_growth_matches_hand_calculation():
    c = Company("Test", 2025, revenue=1000, expenses=600, cash=450, debt=0)
    a = Assumptions(revenue_growth=0.10, expense_growth=0.05, horizon_years=2)
    results = simulate(c, a)

    #year 1
    assert results[0].revenue == pytest.approx(1100)
    assert results[0].expenses == pytest.approx(630)
    assert results[0].profit == pytest.approx(470)
    assert results[0].cash == pytest.approx(920)

    #year 2
    assert results[1].revenue == pytest.approx(1210)
    assert results[1].expenses == pytest.approx(661.5)
    assert results[1].profit == pytest.approx(548.5)
    assert results[1].cash == pytest.approx(1468.5)
    
def test_losing_company_cash_falls_and_goes_negative():
    c = Company("Losing Co", 2025, revenue=500, expenses=800, cash=1000, debt=0)
    a = Assumptions(revenue_growth=0, expense_growth=0, horizon_years=4)
    results = simulate(c, a)

    for r in results:
        assert r.profit == pytest.approx(-300)

    assert results[0].cash == pytest.approx(700)
    assert results[1].cash == pytest.approx(400)
    assert results[2].cash == pytest.approx(100)
    assert results[3].cash == pytest.approx(-200)

    cash_values = [r.cash for r in results]
    assert cash_values == sorted(cash_values, reverse=True)

BASE = Company("Test", 2025, revenue=1000, expenses=600, cash=450, debt=0)
FLAT = Assumptions(revenue_growth=0, expense_growth=0, horizon_years=3)
EXPAND = Decision("expand", 2027, {"initial_investment": 300, "annual_cost": 50, "additional_revenue": 100})
LOAN = Decision("loan", 2026, {"principal": 200, "interest_rate": 0.10, "term_years": 2})


def test_expand_changes_forecast():
    results = simulate(BASE, FLAT, (EXPAND,))
    # 2026: 450 + 400 baseline profit = 850
    # 2027: 850 + (1100 - 650) - 300 investment = 1000
    # 2028: 1000 + 450 = 1450
    assert [r.cash for r in results] == pytest.approx([850, 1000, 1450])


def test_loan_changes_cash_and_debt():
    results = simulate(BASE, FLAT, (LOAN,))
    # 2026: 450 + (400 - 20 interest) + 200 proceeds - 100 repayment = 930
    # 2027: 930 + (400 - 10 interest) - 100 repayment = 1220
    # 2028: 1220 + 400 = 1620 (loan fully repaid)
    assert [r.cash for r in results] == pytest.approx([930, 1220, 1620])
    assert [r.debt for r in results] == pytest.approx([100, 0, 0])


def test_multiple_decisions_add_together():
    results = simulate(BASE, FLAT, (EXPAND, LOAN))
    # baseline 450 + 3 * 400 = 1650
    # expand: 2 * (100 - 50) - 300 = -200; loan: -(20 + 10) interest = -30
    assert results[-1].cash == pytest.approx(1420)


def test_decision_before_forecast_raises():
    early = Decision("expand", 2025, EXPAND.params)
    with pytest.raises(ValueError):
        simulate(BASE, FLAT, (early,))