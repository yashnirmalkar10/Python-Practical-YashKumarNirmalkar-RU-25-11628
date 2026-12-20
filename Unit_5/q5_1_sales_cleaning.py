# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

nan = np.nan
rows = [
    (1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 55000),
    (1002, "2026-01-07", "South", "Furniture", "Chair", 10, 2500),
    (1003, "2026-01-09", "East", "Electronics", "Phone", 5, 20000),
    (1004, "2026-01-12", "West", "Stationery", "Pen Box", 50, 120),
    (1005, "2026-01-15", "North", "Furniture", "Desk", nan, 7000),     # missing units
    (1006, "2026-01-18", "South", "Electronics", "Tablet", 4, nan),    # missing price
    (1007, "2026-01-20", nan, "Stationery", "Notebook", 80, 60),       # missing region
    (1008, "2026-01-22", "East", "Furniture", "Shelf", 6, 3200),
    (1009, "2026-01-25", "West", nan, "Monitor", 7, 9500),             # missing category
    (1010, "2026-01-28", "North", "Electronics", "Phone", 6, 21000),
    (1011, "2026-02-01", "South", "Stationery", "Marker", 40, 35),
    (1012, "2026-02-04", "East", "Electronics", "Laptop", 2, 58000),
    (1013, "2026-02-06", "West", "Furniture", "Chair", 8, 2600),
    (1014, "2026-02-09", "North", "Stationery", "Pen Box", 60, 125),
    (1015, "2026-02-12", "South", "Electronics", "Phone", 3, 19500),
    (1004, "2026-01-12", "West", "Stationery", "Pen Box", 50, 120),    # duplicate
    (1012, "2026-02-04", "East", "Electronics", "Laptop", 2, 58000),   # duplicate
]
cols = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(rows, columns=cols)
df["Date"] = pd.to_datetime(df["Date"])

print("=== RAW DATA ===")
print(df.to_string(index=False))
print("\nShape:", df.shape)
print("Missing values per column:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# --- cleaning ---
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\n=== AFTER CLEANING === shape:", df.shape, "| missing:", int(df.isna().sum().sum()))

# --- Series arithmetic with index alignment ---
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total = units * price                              # aligned on Order_ID index
df["Total_Sales"] = df["Order_ID"].map(total)
print("\nTotal_Sales (Series) head:\n", total.head())
print("\nCleaned data:")
print(df.to_string(index=False))

# --- loc / iloc ---
print("\n=== loc: Electronics with Total_Sales > 100000 ===")
print(df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 100000),
             ["Order_ID", "Product", "Region", "Total_Sales"]].to_string(index=False))
print("\n=== iloc: first 3 rows, columns 0-4 ===")
print(df.iloc[:3, :5].to_string(index=False))

# --- aggregation ---
print("\n=== Summary by Region ===")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\n=== Summary by Category ===")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\n=== Region x Category (sum of Total_Sales) ===")
print(df.pivot_table(index="Region", columns="Category", values="Total_Sales",
                     aggfunc="sum", fill_value=0))
print("\n=== describe() ===")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("sales_cleaned.csv", index=False)
print("\nSaved: sales_cleaned.csv")
