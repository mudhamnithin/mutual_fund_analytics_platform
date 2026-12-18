
import requests
import pandas as pd
import os

data_folder = "data/raw"

schemes = {
    125497: "HDFC Top 100",
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip"
}

os.makedirs(data_folder, exist_ok=True)

for code, name in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        print("\n------------------------------------")
        print("Expected Scheme:", name)
        print("Requested Code:", code)

        if data.get("status") != "SUCCESS" or not data.get("data"):
            print("No NAV data found")
            continue

        actual_code = data["meta"]["scheme_code"]
        actual_name = data["meta"]["scheme_name"]

        print("API Scheme Code:", actual_code)
        print("Actual Scheme Name:", actual_name)

        if str(actual_code) != str(code):
            print("Warning: Scheme code mismatch")
            continue

        df = pd.DataFrame(data["data"])

        df["scheme_code"] = actual_code
        df["scheme_name"] = actual_name

        df = df[["scheme_code", "scheme_name", "date", "nav"]]

        file_path = os.path.join(data_folder, f"live_nav_{code}.csv")

        df.to_csv(file_path, index=False)

        print("Records:", len(df))
        print("Saved:", file_path)
        print(df.head())

        if name.lower() not in actual_name.lower():
            print("Warning: Expected and actual scheme names differ")

    except requests.exceptions.RequestException as error:
        print("API Error:", error)

    except (KeyError, ValueError) as error:
        print("Data Processing Error:", error)

print("\nNAV fetching and verification completed!")
