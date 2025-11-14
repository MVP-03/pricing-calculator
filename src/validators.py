from typing import List
from .models import CostInputs, ValueInputs


def validate_cost_inputs(cost: CostInputs) -> List[str]:
    errors = []
    if cost.cogs_per_unit < 0:
        errors.append('cogs_per_unit must be >= 0')
    if cost.monthly_fixed_costs < 0:
        errors.append('monthly_fixed_costs must be >= 0')
    if not (0 < cost.target_margin_pct < 100):
        errors.append('target_margin_pct must be between 0 and 100')
    return errors


def validate_value_inputs(value: ValueInputs) -> List[str]:
    errors = []
    if value.annual_value_delivered_usd <= 0:
        errors.append('annual_value_delivered_usd must be positive')
    if not (0 < value.value_capture_rate <= 1):
        errors.append('value_capture_rate must be in (0, 1]')
    if not (0 <= value.competitive_discount < 1):
        errors.append('competitive_discount must be in [0, 1)')
    return errors
