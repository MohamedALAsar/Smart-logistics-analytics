import pandas as pd
import os

DATA_PATH = "data/raw/archive"

files = [file for file in os.listdir(DATA_PATH) if file.endswith(".csv")]

for file in files:
    df = pd.read_csv(os.path.join(DATA_PATH, file))

    print("\n" + "=" * 60)
    print("DATASET:", file)
    print("=" * 60)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nData Types:")
    print(df.dtypes)

print("\nDATA QUALITY ANALYSIS COMPLETED")