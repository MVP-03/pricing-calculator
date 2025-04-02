from dataclasses import dataclass
from typing import Optional


@dataclass
class CostInputs:
    cogs_per_unit: float
    monthly_fixed_costs: float
    target_margin_pct: float


@dataclass
class ValueInputs:
    annual_value_delivered_usd: float
    value_capture_rate: float
    competitive_discount: float = 0.0


@dataclass
class PricingResult:
    cost_plus_price: float
    value_based_price: float
    recommended_price: float
    margin_at_recommended: float
    rationale: str
