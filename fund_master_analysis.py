import pandas as pd
import glob

fund_file = glob.glob("data/raw/*01_fund_master.csv")[0]

funds = pd.read_csv(fund_file)

print("\nFUND MASTER ANALYSIS")

print("\nUnique Fund Houses:")
print(funds["fund_house"].unique())

print("\nUnique Categories:")
print(funds["category"].unique())

print("\nUnique Sub-Categories:")
print(funds["sub_category"].unique())

print("\nUnique Risk Grades:")
print(funds["risk_category"].unique())

print("\nTOTAL COUNTS")

print("Total Funds:", len(funds))
print("Fund Houses:", funds["fund_house"].nunique())
print("Categories:", funds["category"].nunique())
print("Sub-Categories:", funds["sub_category"].nunique())
print("Risk Grades:", funds["risk_category"].nunique())