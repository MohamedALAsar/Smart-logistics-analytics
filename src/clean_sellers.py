import pandas as pd
import os

DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(
    os.path.join(DATA_PATH, "olist_sellers_dataset.csv")
)

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Standardize text columns
df["seller_city"] = df["seller_city"].str.strip().str.lower()
df["seller_state"] = df["seller_state"].str.strip().str.upper()

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_sellers.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

print("\nSellers dataset cleaned successfully!")