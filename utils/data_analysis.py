import pandas as pd

# Load dataset
df = pd.read_csv("data/store_sales_data (2).csv")

print("=" * 60)
print("NETWORKIQ - DATA ANALYSIS")
print("=" * 60)

# Top 10 selling products
top_products = (
    df.groupby("Product Name")["Quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop 10 Selling Products:")
print(top_products)

# Sales by Region
region_sales = (
    df.groupby("Region")["Quantity"]
      .sum()
      .sort_values(ascending=False)
)

print("\nSales by Region:")
print(region_sales)

# Sales by Category
category_sales = (
    df.groupby("Category of Goods")["Quantity"]
      .sum()
      .sort_values(ascending=False)
)

print("\nSales by Category:")
print(category_sales)