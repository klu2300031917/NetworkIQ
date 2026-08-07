import pandas as pd

# Load the dataset
df = pd.read_csv("data/store_sales_data (2).csv")

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Extract Month and Year
df["Month"] = df["Order Date"].dt.month
df["Year"] = df["Order Date"].dt.year

# Calculate monthly demand for each product
monthly_demand = (
    df.groupby(["Product Name", "Year", "Month"])["Quantity"]
      .sum()
      .reset_index()
)

print("=" * 60)
print("MONTHLY DEMAND")
print("=" * 60)

print(monthly_demand.head(20))