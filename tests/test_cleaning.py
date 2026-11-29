"""Unit tests for the sales data cleaning pipeline."""

import unittest
import pandas as pd
from src.cleaning import clean_sales_data
from src.analysis import calculate_summary


class TestSalesCleaning(unittest.TestCase):
    def setUp(self):
        self.raw = pd.DataFrame({
            "Order Date": ["2024-01-02", "2024-01-03", "not-a-date", "2024-01-02"],
            "Product": ["Notebook", "Pen", "Invalid", "Notebook"],
            "Quantity Ordered": [2, 5, 1, 2],
            "Price Each": [3.5, 1.2, 4.0, 3.5],
        })

    def test_cleaning_removes_invalid_and_duplicate_rows(self):
        cleaned = clean_sales_data(self.raw)
        self.assertEqual(len(cleaned), 2)
        self.assertAlmostEqual(cleaned["revenue"].sum(), 13.0)
        self.assertIn("month", cleaned.columns)
        self.assertIn("day", cleaned.columns)

    def test_summary_metrics(self):
        cleaned = clean_sales_data(self.raw)
        summary = calculate_summary(cleaned)
        self.assertEqual(summary["transaction_count"], 2)
        self.assertEqual(summary["total_units_sold"], 7.0)
        self.assertAlmostEqual(summary["total_revenue"], 13.0)

    def test_missing_required_column_raises_error(self):
        with self.assertRaises(ValueError):
            clean_sales_data(pd.DataFrame({"Product": ["Pen"]}))


if __name__ == "__main__":
    unittest.main()
