import dataclasses
import pytest
from backend.engine.decisions import Decision, Effect, DECISION_REGISTRY, get_effect


def test_effect_defaults_to_zero():
    e = Effect()
    assert e.revenue == 0
    assert e.expenses == 0
    assert e.cash == 0
    assert e.debt == 0


def test_decision_is_immutable():
    d = Decision("expand", 2026, {"initial_investment": 100})
    with pytest.raises(dataclasses.FrozenInstanceError):
        d.year = 2027


def test_unknown_decision_type_raises():
    with pytest.raises(ValueError):
        get_effect(Decision("does_not_exist", 2026), 2026)


def test_registered_type_is_used(monkeypatch):
    # monkeypatch adds the test type temporarily and removes it after the test
    monkeypatch.setitem(DECISION_REGISTRY, "test_type", lambda d, year: Effect(cash=-5))
    assert get_effect(Decision("test_type", 2026), 2026) == Effect(cash=-5)

def test_expand_is_registered():
    assert "expand" in DECISION_REGISTRY


def test_expand_has_no_effect_before_start_year():
    d = Decision("expand", 2026, {"initial_investment": 100, "annual_cost": 10, "additional_revenue": 50})
    assert get_effect(d, 2025) == Effect()


def test_expand_matches_hand_calculation():
    d = Decision("expand", 2026, {
        "initial_investment": 150_000,
        "annual_cost": 80_000,
        "additional_revenue": 180_000,
        "revenue_growth": 0.06,
    })

    # 2026 (start year)
    e = get_effect(d, 2026)
    assert e.revenue == pytest.approx(180_000)
    assert e.expenses == pytest.approx(80_000)
    assert e.cash == pytest.approx(-150_000)

    # 2027
    e = get_effect(d, 2027)
    assert e.revenue == pytest.approx(190_800)
    assert e.expenses == pytest.approx(80_000)
    assert e.cash == pytest.approx(0)

    # 2028
    assert get_effect(d, 2028).revenue == pytest.approx(202_248)


def test_expand_revenue_is_flat_without_growth_param():
    d = Decision("expand", 2026, {"initial_investment": 100, "annual_cost": 10, "additional_revenue": 50})
    assert get_effect(d, 2026).revenue == pytest.approx(50)
    assert get_effect(d, 2029).revenue == pytest.approx(50)

def test_marketing_is_registered():
    assert "marketing" in DECISION_REGISTRY


def test_marketing_has_no_effect_before_start_year():
    d = Decision("marketing", 2026, {"annual_spend": 10, "additional_revenue": 50})
    assert get_effect(d, 2025) == Effect()


def test_marketing_matches_hand_calculation():
    d = Decision("marketing", 2026, {
        "annual_spend": 50_000,
        "additional_revenue": 120_000,
        "revenue_growth": 0.10,
        "duration_years": 2,
    })

    # 2026 (start year)
    e = get_effect(d, 2026)
    assert e.revenue == pytest.approx(120_000)
    assert e.expenses == pytest.approx(50_000)
    assert e.cash == pytest.approx(0)

    # 2027 (last year of the campaign)
    e = get_effect(d, 2027)
    assert e.revenue == pytest.approx(132_000)
    assert e.expenses == pytest.approx(50_000)


def test_marketing_stops_after_duration():
    d = Decision("marketing", 2026, {
        "annual_spend": 50_000,
        "additional_revenue": 120_000,
        "duration_years": 2,
    })
    assert get_effect(d, 2028) == Effect()
    assert get_effect(d, 2030) == Effect()


def test_marketing_runs_indefinitely_without_duration():
    d = Decision("marketing", 2026, {"annual_spend": 10, "additional_revenue": 50})
    assert get_effect(d, 2040).revenue == pytest.approx(50)
    assert get_effect(d, 2040).expenses == pytest.approx(10)

def test_loan_is_registered():
    assert "loan" in DECISION_REGISTRY


def test_loan_has_no_effect_before_start_year():
    d = Decision("loan", 2026, {"principal": 100, "interest_rate": 0.05, "term_years": 2})
    assert get_effect(d, 2025) == Effect()


def test_loan_matches_hand_calculation():
    d = Decision("loan", 2026, {
        "principal": 200_000,
        "interest_rate": 0.05,
        "term_years": 4,
    })

    # 2026 (start year: proceeds in, first repayment out)
    e = get_effect(d, 2026)
    assert e.expenses == pytest.approx(10_000)
    assert e.cash == pytest.approx(150_000)
    assert e.debt == pytest.approx(150_000)

    # 2027
    e = get_effect(d, 2027)
    assert e.expenses == pytest.approx(7_500)
    assert e.cash == pytest.approx(-50_000)
    assert e.debt == pytest.approx(-50_000)

    # 2029 (final year)
    e = get_effect(d, 2029)
    assert e.expenses == pytest.approx(2_500)
    assert e.cash == pytest.approx(-50_000)
    assert e.debt == pytest.approx(-50_000)


def test_loan_has_no_effect_after_term():
    d = Decision("loan", 2026, {"principal": 200_000, "interest_rate": 0.05, "term_years": 4})
    assert get_effect(d, 2030) == Effect()
    assert get_effect(d, 2035) == Effect()


def test_loan_cash_and_debt_net_to_zero_over_term():
    d = Decision("loan", 2026, {"principal": 200_000, "interest_rate": 0.05, "term_years": 4})
    effects = [get_effect(d, y) for y in range(2026, 2031)]
    assert sum(e.cash for e in effects) == pytest.approx(0)
    assert sum(e.debt for e in effects) == pytest.approx(0)