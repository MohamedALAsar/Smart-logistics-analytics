import pandas as pd
import os

DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(
    os.path.join(DATA_PATH, "olist_products_dataset.csv")
)

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Missing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Standardize category names
df["product_category_name"] = (
    df["product_category_name"]
    .str.strip()
    .str.lower()
)

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_products.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Missing Values:")
print(df.isnull().sum())

print("\nProducts dataset cleaned successfully!")