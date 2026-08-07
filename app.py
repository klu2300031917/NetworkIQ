import pandas as pd

# Load dataset
df = pd.read_csv("data/store_sales_data (2).csv")

print("========== ALL COLUMNS ==========")

for i, col in enumerate(df.columns, start=1):
    print(f"{i}. {col}")