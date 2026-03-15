import pandas as pd
df=pd.read_csv("data/data.csv")

print(df.shape)
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())

print(df.isnull())
print(df.isnull().sum())

df=df.dropna()
df=df.drop_duplicates()

print(df.isnull().sum())

print(df.dtypes)

df["Quantity"]=df["Quantity"].astype(int)
print(df.dtypes)

df.to_csv("Cleaned_data.csv",index=False)