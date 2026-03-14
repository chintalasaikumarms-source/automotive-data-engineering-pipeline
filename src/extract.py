import pandas as pd


def extract_cars_data(file_path: str) -> pd.DataFrame:
    """Read the cars dataset."""
    return pd.read_csv(file_path, encoding="latin1")


def extract_brand_data(file_path: str) -> pd.DataFrame:
    """Read the local on-premise brand metadata file."""
    return pd.read_csv(file_path)
