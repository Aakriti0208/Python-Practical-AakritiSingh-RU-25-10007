# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 5 | Question: 5.1
import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": pd.date_range("2026-01-05", periods=15, freq="7D"),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", None, "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                 "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", None,
                 "Electronics", "Clothing", "Grocery"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Oil", "TV", "Jacket",
                "Sugar", "Tablet", "Saree", "Tea", "Camera", "Kurta", "Flour"],
    "Units_Sold": [5, 10, 50, 2, np.nan, 30, 3, 8, 40, 4, 12, 25, 2, np.nan, 45],
    "Unit_Price": [15000, 800, 60, 55000, 1500, 150, 30000, 2500, 45, np.nan, 1800, 200, 40000, 900, 40],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 5]]], ignore_index=True)     # 2 duplicate rows
print("Raw shape:", df.shape, "| missing:\n", df.isna().sum())

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nCleaned shape:", df.shape)

# Series arithmetic (aligned on index)
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nHigh-value orders (loc):")
print(df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4])

print("\nSummary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df.describe())
