import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/store_sales_data (2).csv")

# Simulate current stock (for MVP)
np.random.seed(42)
df["Current Stock"] = (
    df["Quantity"] + np.random.randint(-5, 6, len(df))
).clip(lower=0)

# Demand = Quantity sold
df["Demand"] = df["Quantity"]

# Calculate stock difference
df["Stock Difference"] = df["Demand"] - df["Current Stock"]

# Recommendation
df["Recommendation"] = np.where(
    df["Stock Difference"] > 0,
    "Transfer Required",
    "Stock Sufficient"
)

print(df[
    [
        "Product Name",
        "Demand",
        "Current Stock",
        "Stock Difference",
        "Recommendation"
    ]
].head(20))