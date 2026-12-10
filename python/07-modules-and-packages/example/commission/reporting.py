from .calculator import calculate_commission
from .validation import validate_record

def build_report(records: list[object]) -> dict[str, object]:
    processed, failed = [], []
    for position, record in enumerate(records, start=1):
        try:
            validated = validate_record(record)
        except (ValueError, TypeError, KeyError) as error:
            failed.append({"position": position, "reason": str(error)})
        else:
            commission = calculate_commission(validated["sales"])
            processed.append({"id": validated["id"], "name": validated["name"], "commission": format(commission, ".2f")})
    return {"processed": processed, "failed": failed, "summary": {"processed_count": len(processed), "failed_count": len(failed)}}
