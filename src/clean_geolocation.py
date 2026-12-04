import pandas as pd
import os

DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(
    os.path.join(DATA_PATH, "olist_geolocation_dataset.csv")
)

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

# Remove exact duplicate rows
df = df.drop_duplicates()

# Convert coordinates to numeric
df["geolocation_lat"] = pd.to_numeric(
    df["geolocation_lat"], errors="coerce"
)

df["geolocation_lng"] = pd.to_numeric(
    df["geolocation_lng"], errors="coerce"
)

# Remove invalid coordinates
df = df[
    df["geolocation_lat"].between(-90, 90)
    & df["geolocation_lng"].between(-180, 180)
]

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_geolocation.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

print("\nGeolocation dataset cleaned successfully!")