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