"""Utilities for loading one or more sales CSV files."""

from pathlib import Path
import pandas as pd


def load_sales_data(data_path: str | Path) -> pd.DataFrame:
    """Load a CSV file or combine every CSV file in a directory.

    Args:
        data_path: Path to a CSV file or a directory containing CSV files.

    Returns:
        A DataFrame containing all loaded rows.

    Raises:
        FileNotFoundError: If the path or matching CSV files do not exist.
        ValueError: If no CSV files are found in a directory.
    """
    path = Path(data_path)
    if not path.exists():
        raise FileNotFoundError(f"Data path does not exist: {path}")

    if path.is_file():
        if path.suffix.lower() != ".csv":
            raise ValueError("Input file must be a CSV file.")
        return pd.read_csv(path)

    csv_files = sorted(path.glob("*.csv"))
    if not csv_files:
        raise ValueError(f"No CSV files found in directory: {path}")

    frames = [pd.read_csv(file) for file in csv_files]
    return pd.concat(frames, ignore_index=True)
