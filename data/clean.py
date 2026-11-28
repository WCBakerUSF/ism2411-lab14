import pandas as pd

df = pd.read_csv('messy_sales.csv')

#---Exercise 1---

print(df.head())
print(df.info())
print(df.isnull().sum())

#-