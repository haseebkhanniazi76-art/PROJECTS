import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
RAW_FILE = os.path.join(BASE, "data", "raw", "PANDAS_raw_data.csv")
CLEAN_FILE = os.path.join(BASE, "data", "cleaned", "PANDAS_cleaned_data.csv")

# 1. Load everything as text so nothing is changed by pandas while reading
df = pd.read_csv(RAW_FILE, dtype=str, keep_default_na=False)
print("Raw data:", df.shape)

# 2. Remove extra spaces from every text column
df = df.apply(lambda col: col.str.strip())

# 3. Turn placeholder values into real missing values (NaN)
df = df.replace({"": np.nan, "nan": np.nan, "N/A": np.nan,
                 "UNKNOWN": np.nan, "ERROR": np.nan})

# 4. Remove duplicate rows
df = df.drop_duplicates()
print("After removing duplicates:", df.shape)

# 5. Fix text columns (names, city, category, branch, status)
for col in ["Customer_Name", "City", "Product_Category",
            "Product_SubCategory", "Store_Branch", "Delivery_Status"]:
    df[col] = df[col].str.title()

# 6. Gender: M / m / MALE / Male  ->  Male,  F / f / FEMALE  ->  Female
df["Gender"] = df["Gender"].str[0].str.upper().map({"M": "Male", "F": "Female"})

# 7. Payment method: one spelling for each method
payment_map = {
    "cash_on_delivery": "COD",
    "cod": "COD",
    "credit_card": "Credit Card",
    "credit card": "Credit Card",
    "jazzcash": "JazzCash",
    "easypaisa": "EasyPaisa",
    "bank transfer": "Bank Transfer",
}
df["Payment_Method"] = df["Payment_Method"].str.lower().map(payment_map)

# 8. Yes / No columns: Y, YES, yes, N, NO, no  ->  Yes / No
yes_no_map = {"y": "Yes", "n": "No"}
for col in ["Is_VIP_Member", "Return_Requested"]:
    df[col] = df[col].str[0].str.lower().map(yes_no_map)

# 9. Numeric columns
df["Unit_Price_PKR"] = df["Unit_Price_PKR"].str.replace("PKR", "", regex=False)
df["Discount_Percent"] = df["Discount_Percent"].str.replace("%", "", regex=False)
number_cols = ["Customer_Age", "Customer_Rating", "Quantity_Ordered",
               "Unit_Price_PKR", "Discount_Percent", "Total_Amount_PKR",
               "Shipping_Cost_PKR"]
for col in number_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 10. Rebuild missing price / quantity / total.
#     In this data Total = Quantity x Unit price, so any one of the
#     three can be calculated from the other two.
df["Total_Amount_PKR"] = df["Total_Amount_PKR"].fillna(
    df["Quantity_Ordered"] * df["Unit_Price_PKR"])
df["Unit_Price_PKR"] = df["Unit_Price_PKR"].fillna(
    df["Total_Amount_PKR"] / df["Quantity_Ordered"])
df["Quantity_Ordered"] = df["Quantity_Ordered"].fillna(
    df["Total_Amount_PKR"] / df["Unit_Price_PKR"])

# Rows where two of the three values are missing cannot be rebuilt
before = len(df)
df = df.dropna(subset=["Quantity_Ordered", "Unit_Price_PKR", "Total_Amount_PKR"])
print("Rows dropped (price/quantity/total not recoverable):", before - len(df))

# 11. Dates come in two formats: 08-20-23 (month-day-year) and 24/12/2023 (day/month/year)
def fix_date(value):
    if pd.isna(value):
        return pd.NaT
    if "/" in value:
        return pd.to_datetime(value, format="%d/%m/%Y")
    return pd.to_datetime(value, format="%m-%d-%y")

df["Order_Date"] = df["Order_Date"].apply(fix_date).dt.strftime("%Y-%m-%d")

# 12. Fill the remaining gaps
df["Customer_Age"] = df["Customer_Age"].fillna(df["Customer_Age"].median())
df["Customer_Rating"] = df["Customer_Rating"].fillna(df["Customer_Rating"].median())
df["Shipping_Cost_PKR"] = df["Shipping_Cost_PKR"].fillna(df["Shipping_Cost_PKR"].median())
df["Discount_Percent"] = df["Discount_Percent"].fillna(0)      # no discount recorded
df["Customer_Feedback"] = df["Customer_Feedback"].fillna("No feedback")
df["Return_Requested"] = df["Return_Requested"].fillna("Unknown")

# 13. Final data types
int_cols = ["Customer_Age", "Quantity_Ordered", "Unit_Price_PKR",
            "Discount_Percent", "Total_Amount_PKR", "Shipping_Cost_PKR"]
df[int_cols] = df[int_cols].round().astype(int)
df["Customer_Rating"] = df["Customer_Rating"].round(1)
df["Transaction_ID"] = df["Transaction_ID"].astype(int)

df = df.sort_values("Transaction_ID").reset_index(drop=True)

# 14. Save
os.makedirs(os.path.dirname(CLEAN_FILE), exist_ok=True)
df.to_csv(CLEAN_FILE, index=False)
print("Cleaned data:", df.shape)
print("Saved to:", CLEAN_FILE)
