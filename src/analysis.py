"""Sales metrics, summaries, and chart generation."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def calculate_summary(data: pd.DataFrame) -> dict:
    """Calculate high-level sales performance metrics."""
    if data.empty:
        raise ValueError("Cannot analyze an empty dataset.")
    order_count = int(len(data))
    total_revenue = float(data["revenue"].sum())
    total_units = float(data["quantity"].sum())
    return {
        "total_revenue": total_revenue,
        "total_units_sold": total_units,
        "transaction_count": order_count,
        "average_transaction_value": total_revenue / order_count,
        "unique_products": int(data["product"].nunique()),
    }


def create_sales_summaries(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Create monthly, product, and daily revenue summaries."""
    monthly = data.groupby("month", as_index=False)["revenue"].sum().sort_values("month")
    products = data.groupby("product", as_index=False).agg(
        revenue=("revenue", "sum"), units_sold=("quantity", "sum")
    ).sort_values("revenue", ascending=False)
    daily = data.groupby("day", as_index=False)["revenue"].sum().sort_values("day")
    return monthly, products, daily


def create_charts(monthly: pd.DataFrame, products: pd.DataFrame, daily: pd.DataFrame, output_dir: str | Path) -> None:
    """Save monthly, top-product, and daily revenue charts as PNG files."""
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly["month"], monthly["revenue"], marker="o")
    ax.set(title="Monthly Revenue", xlabel="Month", ylabel="Revenue")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(output / "monthly_revenue.png", dpi=150)
    plt.close(fig)

    top = products.head(10).sort_values("revenue")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top["product"], top["revenue"])
    ax.set(title="Top 10 Products by Revenue", xlabel="Revenue", ylabel="Product")
    fig.tight_layout()
    fig.savefig(output / "top_products.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(daily["day"], daily["revenue"])
    ax.set(title="Daily Revenue", xlabel="Date", ylabel="Revenue")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(output / "daily_revenue.png", dpi=150)
    plt.close(fig)
