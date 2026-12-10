from decimal import Decimal
from typing import TypedDict

class ValidatedSalesRecord(TypedDict):
    id: int
    name: str
    sales: Decimal

def validate_record(record: object) -> ValidatedSalesRecord:
    if not isinstance(record, dict):
        raise TypeError("Record must be a dictionary.")
    record_id, name, raw_sales = record["id"], record["name"], record["sales"]
    if type(record_id) is not int or record_id <= 0:
        raise ValueError("ID must be a positive integer.")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name must be a non-empty string.")
    if not isinstance(raw_sales, str):
        raise TypeError("Sales must be a string.")
    sales = Decimal(int(raw_sales))
    if sales < 0:
        raise ValueError("Sales cannot be negative.")
    return {"id": record_id, "name": name, "sales": sales}
