import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/store_sales_data (2).csv")

# Simulate stock
np.random.seed(42)
df["Current Stock"] = (
    df["Quantity"] + np.random.randint(-5, 6, len(df))
).clip(lower=0)

df["Demand"] = df["Quantity"]
df["Transfer Qty"] = (df["Demand"] - df["Current Stock"]).clip(lower=0)

# Show only products needing transfer
transfer_df = df[df["Transfer Qty"] > 0]

print("=" * 60)
print("TRANSFER RECOMMENDATIONS")
print("=" * 60)

for _, row in transfer_df.head(10).iterrows():

    print(f"""
Product        : {row['Product Name']}
Region         : {row['Region']}
Outlet Type    : {row['Outlet Type']}

Demand         : {row['Demand']}
Current Stock  : {row['Current Stock']}
Transfer Qty   : {row['Transfer Qty']}

Reason:
Demand is greater than available stock.
""")

    print("-" * 60)