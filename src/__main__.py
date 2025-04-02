import sys
import json
from src.models import CostInputs, ValueInputs
from src.calculator import calculate


def main():
    if len(sys.argv) < 2:
        print('Usage: python -m src <input.json>')
        sys.exit(1)
    with open(sys.argv[1]) as f:
        data = json.load(f)
    cost = CostInputs(**data['cost'])
    value = ValueInputs(**data['value'])
    units = data.get('units_per_month', 1)
    blend = data.get('blend_weight', 0.5)
    result = calculate(cost, value, units, blend)
    print(f'Cost-plus price:   ${result.cost_plus_price:>10,.2f}')
    print(f'Value-based price: ${result.value_based_price:>10,.2f}')
    print(f'Recommended price: ${result.recommended_price:>10,.2f}')
    print(f'Margin:            {result.margin_at_recommended:>9.1f}%')
    print(f'Rationale:         {result.rationale}')


if __name__ == '__main__':
    main()
