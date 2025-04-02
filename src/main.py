from .models import CostInputs, ValueInputs
from .calculator import calculate


def main() -> None:
    scenarios = [
        {
            'name': 'SMB SaaS - 200 seats/mo',
            'cost': CostInputs(cogs_per_unit=8.0, monthly_fixed_costs=40_000, target_margin_pct=65),
            'value': ValueInputs(annual_value_delivered_usd=60_000, value_capture_rate=0.20, competitive_discount=0.10),
            'units': 200,
        },
        {
            'name': 'Mid-market - 80 seats/mo',
            'cost': CostInputs(cogs_per_unit=12.0, monthly_fixed_costs=40_000, target_margin_pct=65),
            'value': ValueInputs(annual_value_delivered_usd=180_000, value_capture_rate=0.18, competitive_discount=0.05),
            'units': 80,
        },
        {
            'name': 'Enterprise - 30 seats/mo',
            'cost': CostInputs(cogs_per_unit=18.0, monthly_fixed_costs=40_000, target_margin_pct=65),
            'value': ValueInputs(annual_value_delivered_usd=500_000, value_capture_rate=0.15, competitive_discount=0.0),
            'units': 30,
        },
    ]

    print(f"\n  {'Scenario':<32} {'Cost+':<10} {'Value':<10} {'Rec.':<10} {'Margin':>7}  Rationale")
    print(f"  {'-'*32} {'-'*10} {'-'*10} {'-'*10} {'-'*7}  {'-'*40}")

    for s in scenarios:
        r = calculate(s['cost'], s['value'], s['units'])
        print(
            f"  {s['name']:<32} "
            f"${r.cost_plus_price:<9,.0f} "
            f"${r.value_based_price:<9,.0f} "
            f"${r.recommended_price:<9,.0f} "
            f"{r.margin_at_recommended:>6.1f}%  "
            f"{r.rationale}"
        )
    print()


if __name__ == '__main__':
    main()
