import pandas as pd

df = pd.read_csv("data/store_sales_data (2).csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])

# Monthly demand
monthly_demand = (
    df.groupby(["Month", "Product Name"])["Quantity"]
      .sum()
      .reset_index()
)

print(monthly_demand.head(20))