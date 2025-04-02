from .models import CostInputs, ValueInputs, PricingResult
from .cost_plus import cost_plus_price, margin_at_price
from .value_based import value_based_price


def calculate(
    cost: CostInputs,
    value: ValueInputs,
    units_per_month: int,
    blend_weight: float = 0.5,
) -> PricingResult:
    if not (0.0 <= blend_weight <= 1.0):
        raise ValueError('blend_weight must be between 0 and 1')

    cp = cost_plus_price(cost, units_per_month)
    vb = value_based_price(value)
    recommended = round(cp * (1 - blend_weight) + vb * blend_weight, 2)
    margin = margin_at_price(recommended, cost, units_per_month)

    if vb > cp * 2:
        rationale = 'value-based price is well above cost floor - strong value case'
    elif vb < cp:
        rationale = 'value-based price is below cost floor - revisit value prop or cost structure'
    else:
        rationale = 'value-based and cost-plus prices are close - blend is reasonable'

    return PricingResult(
        cost_plus_price=cp,
        value_based_price=vb,
        recommended_price=recommended,
        margin_at_recommended=margin,
        rationale=rationale,
    )
