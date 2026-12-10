from decimal import Decimal
from .calculator import calculate_commission

def validate_amount(amount: Decimal) -> None:
    if not isinstance(amount, Decimal):
        raise TypeError("Amount must be a Decimal.")
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be positive and finite.")
    if amount != amount.to_integral_value():
        raise ValueError("Amount must be in whole dollars.")

class SalesAccount:
    def __init__(self, employee_id: int, name: str, quota: Decimal) -> None:
        if type(employee_id) is not int or employee_id <= 0:
            raise ValueError("Employee ID must be a positive integer.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        validate_amount(quota)
        self._employee_id = employee_id
        self._name = name
        self._quota = quota
        self._sales: list[Decimal] = []

    @property
    def employee_id(self) -> int:
        return self._employee_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def quota(self) -> Decimal:
        return self._quota

    def record_sale(self, amount: Decimal) -> None:
        validate_amount(amount)
        self._sales.append(amount)

    @property
    def sales(self) -> tuple[Decimal, ...]:
        return tuple(self._sales)

    @property
    def total_sales(self) -> Decimal:
        return sum(self._sales, Decimal("0"))

    @property
    def quota_attainment(self) -> Decimal:
        return self.total_sales / self.quota * 100

    @property
    def commission(self) -> Decimal:
        return calculate_commission(self.total_sales)
