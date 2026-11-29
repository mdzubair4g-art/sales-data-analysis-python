"""Run the complete sales data analysis workflow."""

from pathlib import Path
import json
from src.data_loader import load_sales_data
from src.cleaning import clean_sales_data
from src.analysis import calculate_summary, create_sales_summaries, create_charts

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"
FIGURE_DIR = REPORT_DIR / "figures"


def main() -> None:
    raw_data = load_sales_data(DATA_DIR)
    cleaned = clean_sales_data(raw_data)
    summary = calculate_summary(cleaned)
    monthly, products, daily = create_sales_summaries(cleaned)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(REPORT_DIR / "cleaned_sales.csv", index=False)
    monthly.to_csv(REPORT_DIR / "monthly_revenue.csv", index=False)
    products.to_csv(REPORT_DIR / "product_revenue.csv", index=False)
    daily.to_csv(REPORT_DIR / "daily_revenue.csv", index=False)
    create_charts(monthly, products, daily, FIGURE_DIR)

    print("\nSALES ANALYSIS SUMMARY")
    print(json.dumps(summary, indent=2))
    print(f"\nReports saved to: {REPORT_DIR}")
    print(f"Charts saved to: {FIGURE_DIR}")


if __name__ == "__main__":
    main()
