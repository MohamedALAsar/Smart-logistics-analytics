import pandas as pd
from database_connection import engine

file_path = "data/processed/cleaned_payments.csv"

df = pd.read_csv(file_path)

df.to_sql(
    "payments",
    engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Payments data loaded successfully!")
print("Total rows:", len(df))