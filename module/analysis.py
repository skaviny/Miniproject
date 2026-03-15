import pandas as pd

df = pd.read_csv("data/Cleaned_data.csv")

df["Total_revenue"] = df["Quantity"] * df["Price"]

def total_revenue():
    return df["Total_revenue"].sum()

def revenue_by_product():
    return df.groupby("Product")["Total_revenue"].sum()

def revenue_by_category():
    return df.groupby("Category")["Total_revenue"].sum()

def revenue_by_city():
    return df.groupby("City")["Total_revenue"].sum()

def quantity_by_product():
    return df.groupby("Product")["Quantity"].sum()

def top_product():
    revenue = df.groupby("Product")["Total_revenue"].sum()
    return revenue.idxmax()