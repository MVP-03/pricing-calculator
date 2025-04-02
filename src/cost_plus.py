from .models import CostInputs


def cost_plus_price(inputs: CostInputs, units_per_month: int) -> float:
    if units_per_month <= 0:
        raise ValueError('units_per_month must be positive')
    total_cost_per_unit = inputs.cogs_per_unit + (inputs.monthly_fixed_costs / units_per_month)
    return round(total_cost_per_unit / (1 - inputs.target_margin_pct / 100), 2)


def margin_at_price(price: float, inputs: CostInputs, units_per_month: int) -> float:
    if units_per_month <= 0 or price <= 0:
        return 0.0
    total_cost = inputs.cogs_per_unit + (inputs.monthly_fixed_costs / units_per_month)
    return round((price - total_cost) / price * 100, 1)
