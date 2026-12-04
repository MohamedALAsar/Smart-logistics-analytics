import pandas as pd
import os

DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(
    os.path.join(DATA_PATH, "olist_order_payments_dataset.csv")
)

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Convert payment values to numeric
df["payment_sequential"] = pd.to_numeric(
    df["payment_sequential"], errors="coerce"
)

df["payment_installments"] = pd.to_numeric(
    df["payment_installments"], errors="coerce"
)

df["payment_value"] = pd.to_numeric(
    df["payment_value"], errors="coerce"
)

# Standardize payment method
df["payment_type"] = df["payment_type"].str.strip().str.lower()

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_payments.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

print("\nPayments dataset cleaned successfully!")