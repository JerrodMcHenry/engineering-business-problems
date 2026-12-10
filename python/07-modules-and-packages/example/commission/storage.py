import json
from pathlib import Path

def load_records(path: Path) -> list[object]:
    with path.open("r", encoding="utf-8") as file:
        records = json.load(file)
    if not isinstance(records, list):
        raise ValueError("Expected a list of sales records.")
    return records

def save_report(report: dict[str, object], path: Path) -> None:
    with path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
