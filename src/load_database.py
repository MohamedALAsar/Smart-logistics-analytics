import pandas as pd
from database_connection import engine

# Load integrated dataset
file_path = "data/processed/integrated_sales_data.csv"

df = pd.read_csv(file_path)

print("Loading data into PostgreSQL...")

# Upload data to database
df.to_sql(
    "integrated_sales_data",
    engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Data loaded successfully!")
print("Total rows:", len(df))