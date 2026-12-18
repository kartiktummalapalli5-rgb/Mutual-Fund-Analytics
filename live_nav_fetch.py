import requests
import pandas as pd
import os

# Mutual fund scheme codes
schemes = {
    "HDFC_Top100": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

# Create raw data folder
os.makedirs("data/raw", exist_ok=True)

# Fetch NAV for each scheme
for name, code in schemes.items():

    print("\nFetching:", name)

    url = f"https://api.mfapi.in/mf/{code}"

    try:

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        filename = f"data/raw/{name}_nav.csv"

        nav_df.to_csv(filename, index=False)

        print("Scheme:", data["meta"]["scheme_name"])
        print("NAV Records:", nav_df.shape[0])
        print("Saved:", filename)

    except Exception as e:

        print("Error:", e)

print("\nAll NAV fetching operations completed!")
