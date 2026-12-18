import pandas as pd
import glob
import os

# 1. Load Fund Master Dataset

files = glob.glob("data/raw/*fund_master*.csv")

if not files:
    raise FileNotFoundError("Fund Master CSV file not found!")

df = pd.read_csv(files[0])

print("=" * 60)
print("FUND MASTER EXPLORATION")
print("=" * 60)

# 2. Dataset Information

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# 3. Unique Fund Houses

print("\nUnique Fund Houses:")
print(df["fund_house"].unique())

print("\nTotal Fund Houses:")
print(df["fund_house"].nunique())

# 4. Unique Categories

print("\nUnique Categories:")
print(df["category"].unique())

# 5. Unique Sub-Categories

print("\nUnique Sub-Categories:")
print(df["sub_category"].unique())

# 6. Unique Risk Grades

print("\nUnique Risk Grades:")
print(df["risk_category"].unique())

# 7. AMFI Scheme Codes

print("\nAMFI Scheme Codes:")
print(df["amfi_code"].head(10))

print("\nTotal Unique Scheme Codes:")
print(df["amfi_code"].nunique())

# 8. Plan Types

print("\nPlan Types:")
print(df["plan"].unique())

# 9. Missing Values

print("\nMissing Values:")
print(df.isnull().sum())

# 10. Duplicate Records

print("\nDuplicate Records:")
print(df.duplicated().sum())

# 11. Display First Five Records

print("\nFirst Five Records:")
print(df.head())

print("\n" + "=" * 60)
print("FUND MASTER EXPLORATION COMPLETED")
print("=" * 60)