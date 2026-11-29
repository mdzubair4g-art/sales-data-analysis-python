"""Cleaning and standardization functions for sales data."""

import pandas as pd

COLUMN_ALIASES = {
    "order date": "date",
    "sales date": "date",
    "transaction date": "date",
    "product name": "product",
    "item": "product",
    "quantity ordered": "quantity",
    "qty": "quantity",
    "price each": "unit_price",
    "unit price": "unit_price",
    "price": "unit_price",
    "sales": "revenue",
    "total sales": "revenue",
    "total revenue": "revenue",
}


def standardize_columns(data: pd.DataFrame) -> pd.DataFrame:
    """Normalize column labels and map common aliases to standard names."""
    result = data.copy()
    result.columns = [str(column).strip().lower().replace("_", " ").replace("-", " ") for column in result.columns]
    rename_map = {column: COLUMN_ALIASES.get(column, column.replace(" ", "_")) for column in result.columns}
    return result.rename(columns=rename_map)


def clean_sales_data(data: pd.DataFrame) -> pd.DataFrame:
    """Return cleaned sales records with a numeric revenue column.

    Required fields: date, product, quantity, and either unit_price or revenue.
    If revenue is absent, it is calculated as quantity multiplied by unit_price.
    """
    if data.empty:
        raise ValueError("The input sales dataset is empty.")

    result = standardize_columns(data)
    required = {"date", "product", "quantity"}
    missing = required.difference(result.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))
    if "unit_price" not in result.columns and "revenue" not in result.columns:
        raise ValueError("The dataset must contain either unit_price or revenue.")

    result["date"] = pd.to_datetime(result["date"], errors="coerce")
    result["product"] = result["product"].astype("string").str.strip()
    result["quantity"] = pd.to_numeric(result["quantity"], errors="coerce")

    if "unit_price" in result.columns:
        result["unit_price"] = pd.to_numeric(result["unit_price"], errors="coerce")
    if "revenue" in result.columns:
        result["revenue"] = pd.to_numeric(result["revenue"], errors="coerce")
    else:
        result["revenue"] = result["quantity"] * result["unit_price"]

    result = result.dropna(subset=["date", "product", "quantity", "revenue"])
    result = result[result["product"].ne("")]
    result = result[(result["quantity"] > 0) & (result["revenue"] >= 0)]
    if "unit_price" in result.columns:
        result = result[result["unit_price"] >= 0]

    result = result.drop_duplicates().reset_index(drop=True)
    if result.empty:
        raise ValueError("No valid sales records remain after cleaning.")
    result["month"] = result["date"].dt.to_period("M").astype(str)
    result["day"] = result["date"].dt.date.astype(str)
    return result
