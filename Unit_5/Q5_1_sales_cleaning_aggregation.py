# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 5 - Data Manipulation & Visualization (Pandas & Matplotlib)
# Question   : 5.1 - End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1003, 1010],
    "Date": pd.date_range("2026-11-01", periods=15, freq="2D").tolist() + [pd.Timestamp("2026-11-05"), pd.Timestamp("2026-11-19")],
    "Region": ["North", "South", "East", "West", "North", "South", np.nan, "West", "North", "East", "South", "West", "East", "North", "South", "East", "East"],
    "Category": ["Electronics", "Furniture", "Clothing", "Electronics", "Clothing", "Furniture", "Electronics", np.nan, "Furniture", "Electronics", "Clothing", "Furniture", "Electronics", "Clothing", "Electronics", "Clothing", "Electronics"],
    "Product": ["Laptop", "Chair", "Jacket", "Phone", "Shirt", "Desk", "Tablet", "Lamp", "Sofa", "Camera", "Jeans", "Shelf", "Monitor", "Shoes", "Headset", "Jacket", "Camera"],
    "Units_Sold": [5, 12, 30, 8, 45, np.nan, 10, 25, 4, 6, 22, 9, np.nan, 38, 15, 30, 6],
    "Unit_Price": [55000, 3500, 2200, 30000, 800, 9500, 22000, 1200, 28000, np.nan, 1800, 4200, 12000, 2600, 1500, 2200, np.nan],
}
df = pd.DataFrame(data)

print("=== RAW DATA (", df.shape, ") ===")
print(df)
print("\nMissing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---- Cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
for col in ("Units_Sold", "Unit_Price"):
    df[col] = df[col].fillna(df[col].median())            # numeric -> median
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])           # categorical -> mode

# ---- Series arithmetic (index-aligned) ----
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n=== CLEANED DATA ===")
print(df)

# ---- loc / iloc ----
print("\nHigh value orders (loc, Total_Sales > 100000):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4])

# ---- Grouped summaries ----
print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nUnits by Region & Category:")
print(df.groupby(["Region", "Category"]).agg(Units=("Units_Sold", "sum"), Revenue=("Total_Sales", "sum")))
print("\nDescribe():")
print(df.describe())

df.to_csv("cleaned_sales.csv", index=False)
