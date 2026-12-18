
import pandas as pd
import glob

fund_file = glob.glob("data/raw/*01_fund_master.csv")[0]
nav_file = glob.glob("data/raw/*02_nav_history.csv")[0]

funds = pd.read_csv(fund_file)
nav = pd.read_csv(nav_file)

codes = [125497, 119551, 120503, 118632, 119092, 120841]

print("\nSCHEME CODE VALIDATION")

for code in codes:
    fund_name = funds.loc[funds["amfi_code"] == code, "scheme_name"].values
    nav_count = len(nav[nav["amfi_code"] == code])

    print("\nAMFI Code:", code)
    print("Fund Name:", fund_name[0] if len(fund_name) else "Not Found")
    print("Historical NAV Records:", nav_count)
