import pandas as pd
import glob

fund_file = glob.glob("data/raw/*01_fund_master.csv")[0]
nav_file = glob.glob("data/raw/*02_nav_history.csv")[0]

funds = pd.read_csv(fund_file)
nav = pd.read_csv(nav_file)

fund_codes = set(funds["amfi_code"])
nav_codes = set(nav["amfi_code"])

missing_codes = fund_codes - nav_codes
extra_codes = nav_codes - fund_codes

print("\nCOMPLETE AMFI CODE VALIDATION")

print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV History Codes:", len(nav_codes))

print("\nCodes Missing in NAV History:")
print(missing_codes)

print("\nExtra Codes in NAV History:")
print(extra_codes)

print("\nValidation Summary")
print("Missing Codes:", len(missing_codes))
print("Extra Codes:", len(extra_codes))