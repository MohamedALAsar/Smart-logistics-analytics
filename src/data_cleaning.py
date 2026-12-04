import pandas as pd
import os

# Dataset path
DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

# Create processed folder if it doesn't exist
os.makedirs(OUTPUT_PATH, exist_ok=True)

# Load orders dataset
df = pd.read_csv(os.path.join(DATA_PATH, "olist_orders_dataset.csv"))

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("Duplicates:", df.duplicated().sum())

# Remove confirmed duplicate rows
df = df.drop_duplicates()

# Convert date columns to datetime
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_orders.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("Duplicates:", df.duplicated().sum())

print("\nOrders dataset cleaned successfully!")