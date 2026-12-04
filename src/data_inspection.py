import pandas as pd
import os

DATA_PATH = "data/raw/archive"

files = [
    file for file in os.listdir(DATA_PATH)
    if file.endswith(".csv")
]

print("=" * 50)
print("SMART LOGISTICS ANALYTICS SYSTEM")
print("=" * 50)

for file in files:
    file_path = os.path.join(DATA_PATH, file)
    df = pd.read_csv(file_path)

    print(f"\nDataset Name: {file}")
    print(f"Number of Rows: {df.shape[0]}")
    print(f"Number of Columns: {df.shape[1]}")
    print("-" * 50)

print("\nDATA INSPECTION COMPLETED SUCCESSFULLY")
