import pandas as pd
import os

DATA_PATH = "data/raw/archive"
OUTPUT_PATH = "data/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(
    os.path.join(DATA_PATH, "olist_order_reviews_dataset.csv")
)

print("Before Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

# Remove exact duplicate rows
df = df.drop_duplicates()

# Standardize review text
text_columns = [
    "review_comment_title",
    "review_comment_message"
]

for column in text_columns:
    df[column] = df[column].fillna("").astype(str).str.strip()

# Convert review score to numeric
df["review_score"] = pd.to_numeric(
    df["review_score"], errors="coerce"
)

# Convert review dates to datetime
date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

# Save cleaned dataset
df.to_csv(
    os.path.join(OUTPUT_PATH, "cleaned_reviews.csv"),
    index=False
)

print("\nAfter Cleaning:")
print("Rows:", df.shape[0])
print("Duplicates:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

print("\nReviews dataset cleaned successfully!")