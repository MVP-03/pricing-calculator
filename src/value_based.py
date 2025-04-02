from .models import ValueInputs


def value_based_price(inputs: ValueInputs) -> float:
    if not (0 < inputs.value_capture_rate <= 1):
        raise ValueError('value_capture_rate must be between 0 and 1')
    raw = inputs.annual_value_delivered_usd * inputs.value_capture_rate
    discounted = raw * (1 - inputs.competitive_discount)
    return round(discounted, 2)


def value_per_dollar(price: float, value_delivered: float) -> float:
    if price <= 0:
        return 0.0
    return round(value_delivered / price, 1)
