import pandas as pd
from database_connection import engine

file_path = "data/processed/cleaned_reviews.csv"

df = pd.read_csv(file_path)

print("Loading reviews into PostgreSQL...")

df.to_sql(
    "reviews",
    engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Reviews data loaded successfully!")
print("Total rows:", len(df))