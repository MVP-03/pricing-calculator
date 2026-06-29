from typing import List, Dict
from .models import CostInputs
from .cost_plus import margin_at_price


def price_range(base_price: float, steps: int = 5, spread: float = 0.30) -> List[float]:
    lo = base_price * (1 - spread)
    hi = base_price * (1 + spread)
    step = (hi - lo) / max(steps - 1, 1)
    return [round(lo + i * step, 2) for i in range(steps)]


def sensitivity_table(
    base_price: float,
    cost: CostInputs,
    units_per_month: int,
    steps: int = 5,
    spread: float = 0.30,
) -> List[Dict]:
    rows = []
    for p in price_range(base_price, steps, spread):
        margin = margin_at_price(p, cost, units_per_month)
        rows.append({
            'price':           p,
            'margin_pct':      margin,
            'delta_from_base': round(p - base_price, 2),
        })
    return rows


def breakeven_units(cost: CostInputs, price: float) -> int:
    contribution = price - cost.cogs_per_unit
    if contribution <= 0:
        return -1
    return int(cost.monthly_fixed_costs / contribution) + 1


def margin_cliff(
    cost: CostInputs,
    units_per_month: int,
    floor_margin_pct: float = 20.0,
) -> float:
    """Return the lowest price that still clears floor_margin_pct."""
    total_cost = cost.cogs_per_unit + (cost.monthly_fixed_costs / max(units_per_month, 1))
    return round(total_cost / (1 - floor_margin_pct / 100), 2)
