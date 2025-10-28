from .models import PricingResult


def format_result(result: PricingResult, currency: str = 'USD') -> str:
    sym = '$' if currency == 'USD' else currency + ' '
    lines = [
        f'Cost-plus price:    {sym}{result.cost_plus_price:,.2f}',
        f'Value-based price:  {sym}{result.value_based_price:,.2f}',
        f'Recommended price:  {sym}{result.recommended_price:,.2f}',
        f'Margin at recommend:{result.margin_at_recommended:.1f}%',
        f'Rationale: {result.rationale}',
    ]
    return '\n'.join(lines)


def format_sensitivity_row(row: dict, currency: str = 'USD') -> str:
    sym = '$' if currency == 'USD' else currency + ' '
    delta_sign = '+' if row['delta_from_base'] >= 0 else ''
    return (
        f"Price: {sym}{row['price']:>8.2f}  "
        f"Margin: {row['margin_pct']:>5.1f}%  "
        f"Delta: {delta_sign}{row['delta_from_base']:.2f}"
    )
