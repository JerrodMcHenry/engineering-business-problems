from decimal import Decimal
from commission.sales_account import SalesAccount

def main():
    sarah = SalesAccount(101, "Sarah", Decimal("100000"))
    sarah.record_sale(Decimal("80000"))
    sarah.record_sale(Decimal("40000"))
    print(f"Employee: {sarah.name}")
    print(f"Total sales: ${sarah.total_sales:,.2f}")
    print(f"Quota attainment: {sarah.quota_attainment:.1f}%")
    print(f"Commission: ${sarah.commission:,.2f}")

if __name__ == "__main__":
    main()
