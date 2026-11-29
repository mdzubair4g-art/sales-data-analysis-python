# Sales Data Analysis Using Python

A beginner-friendly, reproducible sales analysis project built with **Python, Pandas, and Matplotlib**. It cleans transaction data, calculates revenue, summarizes sales performance, and creates charts.

## Project features
- Loads one CSV file or combines multiple monthly CSV files.
- Cleans column names, removes invalid rows and duplicates, and parses dates.
- Calculates revenue from quantity and unit price when a revenue column is not provided.
- Reports total revenue, total units sold, order count, average order value, and best-selling products.
- Creates monthly revenue, top-product, and daily-sales charts.
- Exports cleaned data and summary tables to the reports folder.
- Includes automated tests and a small sample dataset so the project can be run immediately.

## Folder structure
```
sales-data-analysis-python/
├── data/
│   └── raw/
│       └── sample_sales.csv
├── reports/
│   └── figures/
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   ├── cleaning.py
│   └── data_loader.py
├── tests/
│   └── test_cleaning.py
├── .gitignore
├── requirements.txt
└── run_analysis.py
```

## 1. Requirements
- Python 3.9 or later
- pip

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## 2. Run with the included sample data
From the project root:
```bash
python run_analysis.py
```

The sample data is intentionally small and is provided only to demonstrate the workflow. The results generated from it are sample results, not real business findings.

## 3. Run with your own sales data
Place one or more CSV files in `data/raw/`, then run:
```bash
python run_analysis.py
```

The loader combines all CSV files in that folder. The program recognizes common column names, including:
- Date / Order Date
- Product / Product Name
- Quantity / Quantity Ordered
- Unit Price / Price Each
- Revenue / Sales (optional; if absent, revenue is calculated as quantity × unit price)

If your column names differ, rename them to these common names before running the analysis. Dates should be parseable by Pandas.

## 4. Output files
After a successful run:
- `reports/cleaned_sales.csv` — cleaned transaction data
- `reports/monthly_revenue.csv` — revenue grouped by month
- `reports/product_revenue.csv` — revenue grouped by product
- `reports/figures/monthly_revenue.png` — monthly revenue chart
- `reports/figures/top_products.png` — top products chart
- `reports/figures/daily_revenue.png` — daily revenue chart

## 5. Run tests
```bash
python -m unittest discover -s tests -v
```

## Analysis methodology
1. Load and combine CSV transaction files.
2. Standardize column names and convert numeric/date fields.
3. Remove duplicate records and rows missing essential values.
4. Calculate revenue where needed.
5. Aggregate revenue by month, product, and date.
6. Export tables and charts for reporting.

## Limitations
The project does not claim to establish causation or forecast future sales. Accuracy depends on the quality and completeness of the input data. The included sample dataset is illustrative; replace it with the dataset required by your assignment for meaningful business conclusions.

## Tools used
Python • Pandas • Matplotlib • unittest
