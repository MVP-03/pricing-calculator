import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest
from src.models import CostInputs, ValueInputs
from src.cost_plus import cost_plus_price, margin_at_price
from src.value_based import value_based_price, value_per_dollar
from src.calculator import calculate

COST = CostInputs(cogs_per_unit=10.0, monthly_fixed_costs=20_000, target_margin_pct=60)
VALUE = ValueInputs(annual_value_delivered_usd=100_000, value_capture_rate=0.20)


def test_cost_plus_above_cogs():
    price = cost_plus_price(COST, 100)
    assert price > COST.cogs_per_unit


def test_cost_plus_reflects_fixed_costs():
    price_high = cost_plus_price(COST, 1000)
    price_low = cost_plus_price(COST, 10)
    assert price_low > price_high


def test_cost_plus_zero_units_raises():
    with pytest.raises(ValueError):
        cost_plus_price(COST, 0)


def test_margin_at_price():
    price = cost_plus_price(COST, 100)
    margin = margin_at_price(price, COST, 100)
    assert abs(margin - COST.target_margin_pct) < 1.0


def test_value_based_price():
    price = value_based_price(VALUE)
    assert price == 20_000.0


def test_value_based_applies_competitive_discount():
    v = ValueInputs(annual_value_delivered_usd=100_000, value_capture_rate=0.20, competitive_discount=0.10)
    price = value_based_price(v)
    assert price == 18_000.0


def test_value_based_invalid_capture_rate():
    with pytest.raises(ValueError):
        value_based_price(ValueInputs(annual_value_delivered_usd=100_000, value_capture_rate=1.5))


def test_value_per_dollar():
    ratio = value_per_dollar(20_000, 100_000)
    assert ratio == 5.0


def test_calculate_returns_result():
    result = calculate(COST, VALUE, 100)
    assert result.cost_plus_price > 0
    assert result.value_based_price > 0
    assert result.recommended_price > 0


def test_calculate_recommended_is_blend():
    result = calculate(COST, VALUE, 100, blend_weight=0.5)
    expected = (result.cost_plus_price + result.value_based_price) / 2
    assert abs(result.recommended_price - expected) < 0.1


def test_calculate_invalid_blend_weight():
    with pytest.raises(ValueError):
        calculate(COST, VALUE, 100, blend_weight=1.5)
