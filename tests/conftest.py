import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from models import CostInputs, ValueInputs


@pytest.fixture
def standard_cost():
    return CostInputs(cogs_per_unit=10.0, monthly_fixed_costs=5000.0, target_margin_pct=30.0)


@pytest.fixture
def standard_value():
    return ValueInputs(annual_value_delivered_usd=50000.0, value_capture_rate=0.10, competitive_discount=0.05)
