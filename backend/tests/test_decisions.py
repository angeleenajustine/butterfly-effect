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