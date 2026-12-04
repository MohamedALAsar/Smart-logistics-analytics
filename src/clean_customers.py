import pandas as pd
import os

DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(
    os.path.join(DATA_PATH, "olist_customers_dataset.csv")
)

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Standardize text columns
text_columns = ["customer_city", "customer_state"]

for column in text_columns:
    df[column] = df[column].str.strip().str.lower()

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_customers.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

print("\nCustomers dataset cleaned successfully!")