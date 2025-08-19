from .models import PricingResult


def apply_discount(result: PricingResult, discount_pct: float) -> PricingResult:
    if not (0.0 <= discount_pct < 100.0):
        raise ValueError('discount_pct must be in [0, 100)')
    factor = 1.0 - discount_pct / 100.0
    discounted = round(result.recommended_price * factor, 2)
    return PricingResult(
        cost_plus_price      = result.cost_plus_price,
        value_based_price    = result.value_based_price,
        recommended_price    = discounted,
        margin_at_recommended= result.margin_at_recommended,
        rationale            = f'{result.rationale} (discounted {discount_pct}%)',
    )


def volume_discount_pct(units: int) -> float:
    if units >= 1000:
        return 20.0
    if units >= 500:
        return 10.0
    if units >= 100:
        return 5.0
    return 0.0
