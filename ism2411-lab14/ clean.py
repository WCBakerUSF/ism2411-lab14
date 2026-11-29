# Self-Assesment Questions
# 1. As a whole, fill feels like the most ambiguous as lets say filling with the mean
# doesn't define any cutoff point
# 2. They would probably not be able to understand the commments or decisions well
# The reset_index can be changed so that it has a more clean row order, and set index=False so that no phantom column is created
# 3. Many of the unit_price values are negative, which confused me as that would imply that the order was paid to the customer, and not the business.
# It confuseed me, but I rationalized that it was actually a refund, more than likely for a late order. 



import pandas as pd

df = pd.read_csv('messy_sales.csv')

#---Exercise 1---

print(df.head())
print(df.info())
print(df.isnull().sum())

# - 'customer_id' is dtype object but contains mixed types (e.g., integers or nulls) and has missing values.
# - 'unit_price' is stored as object (string) due to currency symbols ('$') and commas, requiring cleaning before conversion to float.
# - 'order_date' has inconsistent/missing formats (e.g., 'MM/DD/YYYY' vs 'YYYY-MM-DD') 

#---Exercise 2---
df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())

#---Exercise 3---

print("Shape before:", df.shape) # Shape before

numeric_cols = df.select_dtypes(include='number').columns # Target only certain dtypes
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

df = df.dropna(subset=['order_id', 'order_date']) # Rows missing identifiers get dropped

print("Shape after:", df.shape) # Shape after

#---Exercise 4---

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
nat_count = df["order_date"].isna().sum()
print(f"Dates that became NaT: {nat_count}")

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace(r"\$|,", "", regex=True)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

#---Exercise 5---
dup_count = df.duplicated().sum()
print(f"Duplicate rows found: {dup_count}")

if dup_count > 0:
    print(f"Shape before dedup: {df.shape}")
    df = df.drop_duplicates()
    print(f"Shape after dedup:  {df.shape}")

#---Exercise 6---
print(df.describe())

# 1. quantity_sold max = 9999
#    Business explanation: This is almost certainly a placeholder value
#    someone typed into the form when they didn't know the quantity (or
#    used it as a "to be determined" sentinel). No real customer orders
#    9,999 units in a single transaction. Treat as data entry error.
#
# 2. unit_price min is negative 
#    Business explanation: These are RETURNS. A customer sent back a
#    defective item; the refund flows back to them. This is real money
#    leaving the business and must be kept for accurate P&L reporting.
#
# 3. unit_price mean is far above the median (e.g. mean ≈ 320, median ≈ 45)
#    Business explanation: A small number of high-ticket items (e.g.
#    laptops, appliances) pull the mean up. The distribution is
#    right-skewed, which is normal for retail but worth noting before
#    any model assumes symmetry.

df = df[df["quantity_sold"] != 9999].reset_index(drop=True)

print(f"Shape after dropping 9999-quantity rows: {df.shape}")

#---Exercise 7---
df.to_csv("data/clean_sales.csv", index=False)

df_check = pd.read_csv("data/clean_sales.csv")
print("Without parse_dates:")
print(df_check.info())

df_check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("\nWith parse_dates=['order_date']:")
print(df_check.info())

# Use this exact line to load 
#   df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
