import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import pytest
from models import CostInputs, ValueInputs, PricingResult
from discount import apply_discount, volume_discount_pct


RESULT = PricingResult(
    cost_plus_price=80.0,
    value_based_price=120.0,
    recommended_price=100.0,
    margin_at_recommended=25.0,
    rationale='blend is reasonable',
)


def test_apply_discount():
    discounted = apply_discount(RESULT, 10.0)
    assert discounted.recommended_price == 90.0


def test_apply_discount_zero():
    discounted = apply_discount(RESULT, 0.0)
    assert discounted.recommended_price == 100.0


def test_apply_discount_invalid():
    with pytest.raises(ValueError):
        apply_discount(RESULT, 100.0)


def test_volume_discount_tiers():
    assert volume_discount_pct(50)   == 0.0
    assert volume_discount_pct(100)  == 5.0
    assert volume_discount_pct(500)  == 10.0
    assert volume_discount_pct(1000) == 20.0
