import pandas as pd
from sqlalchemy import create_engine


def load_to_postgres(df: pd.DataFrame, db_url: str, table_name: str = "cars_analytics") -> None:
    engine = create_engine(db_url)
    df.to_sql(table_name, engine, if_exists="replace", index=False)
