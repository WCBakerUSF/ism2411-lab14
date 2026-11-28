import pandas as pd

df = pd.read_csv('messy_sales.csv')

print(df.head())
print(df.info())
print(df.isnull().sum())
