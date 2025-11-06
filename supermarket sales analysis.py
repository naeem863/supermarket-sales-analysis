import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

df = pd.read_csv("supermarket_sales.csv")

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df.drop_duplicates(inplace=True)
df.dropna(inplace=True) 

df['Total'] = df['Quantity'] * df['Price']

city_sales = df.groupby("City")["Total"].sum()
print("\nTotal Sales per City:\n", city_sales)

top_items = df.groupby("Item")["Quantity"].sum().sort_values(ascending=False).head(5)
print("\nTop 5 Selling Items:\n", top_items)

df['Month'] = df['Date'].dt.to_period('M')
monthly_sales = df.groupby("Month")["Total"].sum()
print("\nTotal Revenue per Month:\n", monthly_sales)

total_array = np.array(df["Total"])

avg_sales = np.mean(total_array)
max_sales = np.max(total_array)
min_sales = np.min(total_array)

print("\nAverage Sales:", avg_sales)
print("Max Sales:", max_sales)
print("Min Sales:", min_sales)

discounted_sales = total_array * 0.9

charts_folder = "charts"
os.makedirs(charts_folder, exist_ok=True)

plt.figure(figsize=(8, 5))
top_items.plot(kind='bar')
plt.title("Top 5 Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.tight_layout()
plt.savefig(os.path.join(charts_folder, "top5_products.png"))
plt.close()

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.savefig(os.path.join(charts_folder, "monthly_sales_trend.png"))
plt.close()

summary = pd.DataFrame({
    "Metric": ["Average Sales", "Max Sales", "Min Sales"],
    "Value": [avg_sales, max_sales, min_sales]
})
summary.to_csv("sales_summary.csv", index=False)

print("\n Charts saved in 'charts' folder")
print(" Summary saved as 'sales_summary.csv'")
