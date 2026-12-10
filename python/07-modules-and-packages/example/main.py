from pathlib import Path
import sys
from commission.storage import load_records, save_report
from commission.reporting import build_report

def main() -> int:
    try:
        records = load_records(Path("sales_records.json"))
    except (OSError, ValueError) as error:
        print(f"Unable to load sales records: {error}", file=sys.stderr)
        return 1
    report = build_report(records)
    try:
        save_report(report, Path("commission_report.json"))
    except OSError as error:
        print(f"Unable to save report: {error}", file=sys.stderr)
        return 1
    print("Commission report created successfully.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
