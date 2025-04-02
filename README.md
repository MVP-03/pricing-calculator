# pricing-calculator

Python tool for comparing cost-plus and value-based pricing across deal segments. Outputs a blended recommended price and margin at that price.

## Architecture

```
src/
  models.py       CostInputs, ValueInputs, PricingResult dataclasses
  cost_plus.py    cost_plus_price(), margin_at_price()
  value_based.py  value_based_price(), value_per_dollar()
  calculator.py   calculate() — blends both models into PricingResult
  main.py         runs three SMB / mid-market / enterprise scenarios
tests/
  test_calculator.py
```

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
pytest tests/
```

## Sample output

```
  Scenario                         Cost+      Value      Rec.       Margin  Rationale
  -------------------------------- ---------- ---------- ---------- -------  --------
  SMB SaaS - 200 seats/mo          $571       $10,800    $5,686      56.8%  value-based price is well above cost floor
  Mid-market - 80 seats/mo         $1,043     $30,780    $15,912     63.2%  value-based price is well above cost floor
  Enterprise - 30 seats/mo         $3,238     $75,000    $39,119     65.8%  value-based price is well above cost floor
```

## Motivation

Triggered by a pricing review where we realised our SMB tier was priced 40% below what the market would bear. This tool makes the cost floor and value ceiling visible in one place so the conversation with leadership is grounded in numbers.

## Extending

Pass `blend_weight=0.0` for pure cost-plus or `blend_weight=1.0` for pure value-based. Adjust `competitive_discount` in `ValueInputs` to model pricing pressure from specific competitors.
