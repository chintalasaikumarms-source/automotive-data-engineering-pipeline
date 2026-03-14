import pandas as pd
import re


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace("/", "_", regex=False)
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
        .str.replace("(", "", regex=False)
        .str.replace(")", "", regex=False)
    )
    return df


def extract_numeric_value(value):
    if pd.isna(value):
        return None

    value = str(value).replace(",", "").strip()
    match = re.search(r"\d+(\.\d+)?", value)
    return float(match.group()) if match else None


def classify_price(price):
    if pd.isna(price):
        return "Unknown"
    if price < 50000:
        return "Budget"
    elif price <= 150000:
        return "Mid-Range"
    else:
        return "Luxury"


def classify_performance(hp):
    if pd.isna(hp):
        return "Unknown"
    if hp < 150:
        return "Low Performance"
    elif hp <= 400:
        return "Medium Performance"
    else:
        return "High Performance"


def classify_speed(speed):
    if pd.isna(speed):
        return "Unknown"
    if speed < 180:
        return "Normal"
    elif speed <= 250:
        return "Sport"
    else:
        return "Supercar"


def transform_data(cars_df: pd.DataFrame, brands_df: pd.DataFrame) -> pd.DataFrame:
    cars_df = clean_column_names(cars_df)
    brands_df = clean_column_names(brands_df)

    # Rename columns for consistency
    cars_df = cars_df.rename(columns={
        "company_names": "company",
        "cars_names": "car_name",
        "engines": "engine",
        "cc_battery_capacity": "cc_battery_capacity",
        "horsepower": "horsepower",
        "total_speed": "total_speed",
        "performance0___100_km_h": "performance_0_100_km_h",
        "cars_prices": "car_price",
        "fuel_types": "fuel_type",
        "seats": "seats",
        "torque": "torque"
    })

    # Standardize merge key
    cars_df["company"] = cars_df["company"].astype(str).str.strip().str.upper()
    brands_df["company"] = brands_df["company"].astype(str).str.strip().str.upper()

    # Convert numeric-like columns
    numeric_like_columns = [
        "cc_battery_capacity",
        "horsepower",
        "total_speed",
        "performance_0_100_km_h",
        "car_price",
        "seats",
        "torque",
    ]

    for col in numeric_like_columns:
        if col in cars_df.columns:
            cars_df[f"{col}_numeric"] = cars_df[col].apply(extract_numeric_value)

    if "founded" in brands_df.columns:
        brands_df["founded"] = pd.to_numeric(brands_df["founded"], errors="coerce")

    # New engineered categories
    cars_df["price_category"] = cars_df["car_price_numeric"].apply(classify_price)
    cars_df["performance_category"] = cars_df["horsepower_numeric"].apply(classify_performance)
    cars_df["speed_category"] = cars_df["total_speed_numeric"].apply(classify_speed)

    # Merge datasets
    merged_df = pd.merge(cars_df, brands_df, on="company", how="left")

    return merged_df
