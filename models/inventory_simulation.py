import pandas as pd
import numpy as np

df = pd.read_csv("data/store_sales_data (2).csv")

np.random.seed(42)

df["Current_Stock"] = np.random.randint(20, 300, len(df))

print(df[["Product Name","Quantity","Current_Stock"]].head())