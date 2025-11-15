class PricingError(Exception):
    pass


class InvalidCostInputsError(PricingError):
    def __init__(self, errors: list):
        self.errors = errors
        super().__init__(f'Invalid cost inputs: {errors}')


class InvalidBlendWeightError(PricingError):
    def __init__(self, weight: float):
        super().__init__(f'blend_weight {weight} must be in [0, 1]')


class NegativeMarginError(PricingError):
    def __init__(self, margin: float, price: float):
        super().__init__(f'Margin {margin:.1f}% at price {price:.2f} is below zero')
