import pandas as pd
import os

DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(
    os.path.join(DATA_PATH, "olist_order_items_dataset.csv")
)

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Missing Values:")
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Convert shipping date to datetime
df["shipping_limit_date"] = pd.to_datetime(
    df["shipping_limit_date"],
    errors="coerce"
)

# Ensure numeric columns have correct types
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["freight_value"] = pd.to_numeric(df["freight_value"], errors="coerce")

# Create calculated item total
df["calculated_item_total"] = df["price"] + df["freight_value"]

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_order_items.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Missing Values:")
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

print("\nOrder items dataset cleaned successfully!")