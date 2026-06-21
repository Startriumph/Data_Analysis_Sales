import pandas as pd
df = pd.read_csv("sales.csv")

df["Revenue"] = df["Quantity"] * df["Price"]

total_revenue = df["Revenue"].sum()

best_product = df.groupby("Product")["Quantity"].sum().idxmax()

highest_day = df.loc[df["Revenue"].idxmax()]

print("Sales Data:")
print(df)

print("\nTotal Revenue:", total_revenue)
print("Best Selling Product:", best_product)
print("Highest Revenue Day:", highest_day["Date"], "-", highest_day["Revenue"])