from decimal import Decimal

def calculate_commission(sales: Decimal) -> Decimal:
    if sales < 0:
        raise ValueError("Sales cannot be negative.")
    threshold = Decimal("100000")
    if sales <= threshold:
        return sales * Decimal("0.10")
    return threshold * Decimal("0.10") + (sales - threshold) * Decimal("0.15")
