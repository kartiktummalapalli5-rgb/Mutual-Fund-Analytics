
import pandas as pd


fund_master = pd.read_csv(
    "data/raw/01_fund_master.csv"
)

nav_history = pd.read_csv(
    "data/raw/02_nav_history.csv"
)

master_codes = set(
    pd.to_numeric(
        fund_master["amfi_code"],
        errors="coerce"
    ).dropna().astype(int)
)

nav_codes = set(
    pd.to_numeric(
        nav_history["amfi_code"],
        errors="coerce"
    ).dropna().astype(int)
)


matched_codes = master_codes.intersection(nav_codes)

missing_codes = master_codes - nav_codes

print("=" * 50)
print("AMFI SCHEME CODE VALIDATION")
print("=" * 50)

print("\nTotal Fund Master Codes:", len(master_codes))

print("Total NAV History Codes:", len(nav_codes))

print("Matching Codes:", len(matched_codes))

print("Missing Codes:", len(missing_codes))

print("\nMissing Scheme Codes:")

if missing_codes:
    print(sorted(missing_codes))
else:
    print("No missing scheme codes!")

if len(missing_codes) == 0:

    print("\nVALIDATION SUCCESSFUL")
    print("Every Fund Master code exists in NAV History.")

else:

    print("\nDATA QUALITY ISSUE FOUND")
    print("Some Fund Master codes are missing from NAV History.")

print("=" * 50)
