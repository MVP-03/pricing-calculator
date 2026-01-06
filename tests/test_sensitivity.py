import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from models import CostInputs
from sensitivity import price_range, sensitivity_table, breakeven_units, margin_cliff


COST = CostInputs(cogs_per_unit=10.0, monthly_fixed_costs=5000.0, target_margin_pct=30.0)


def test_price_range_length():
    assert len(price_range(100.0, steps=5)) == 5


def test_price_range_symmetric():
    prices = price_range(100.0, steps=5, spread=0.30)
    assert prices[0] < 100.0 < prices[-1]


def test_sensitivity_table_rows():
    rows = sensitivity_table(100.0, COST, 500, steps=5)
    assert len(rows) == 5
    for row in rows:
        assert 'price' in row
        assert 'margin_pct' in row


def test_breakeven_units_positive():
    units = breakeven_units(COST, price=50.0)
    assert units > 0


def test_breakeven_units_negative_contribution():
    units = breakeven_units(COST, price=5.0)
    assert units == -1


def test_margin_cliff():
    cliff = margin_cliff(COST, units_per_month=500, floor_margin_pct=20.0)
    assert cliff > 0
