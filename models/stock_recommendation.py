import pandas as pd
import numpy as np

df = pd.read_csv("data/store_sales_data (2).csv")

np.random.seed(42)
df["Current_Stock"] = np.random.randint(20,300,len(df))

df["Recommended_Transfer"] = (
    df["Quantity"] - df["Current_Stock"]
)

print(df[
    ["Product Name",
     "Quantity",
     "Current_Stock",
     "Recommended_Transfer"]
].head(20))