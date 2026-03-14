import os
from dotenv import load_dotenv

from extract import extract_cars_data, extract_brand_data
from transform import transform_data
from load import load_to_postgres


def main():
    load_dotenv()

    cars_file = os.getenv("CARS_FILE_PATH")
    brands_file = os.getenv("BRANDS_FILE_PATH")
    db_url = os.getenv("DATABASE_URL")

    print("Extracting cars dataset...")
    cars_df = extract_cars_data(cars_file)

    print("Extracting brand dataset...")
    brands_df = extract_brand_data(brands_file)

    print("Transforming and merging datasets...")
    merged_df = transform_data(cars_df, brands_df)

    print("Loading into PostgreSQL...")
    load_to_postgres(merged_df, db_url)

    print("Pipeline completed successfully.")
    print(f"Rows loaded: {len(merged_df)}")
    print("Columns loaded:")
    print(list(merged_df.columns))


if __name__ == "__main__":
    main()
