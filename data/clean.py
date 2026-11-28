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
