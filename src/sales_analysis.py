import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
csv_path = os.path.join(BASE_DIR, "data", "sales_data.csv")

df = pd.read_csv(csv_path)


df.drop_duplicates(inplace=True)
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)

df['Month'] = df['Order_Date'].dt.month
monthly_sales = df.groupby('Month')['Sales'].sum()

top_customers = df.groupby('Customer_Name')['Sales'].sum().sort_values(ascending=False)

mean_sales = np.mean(df['Sales'])
median_sales = np.median(df['Sales'])
std_sales = np.std(df['Sales'])

print("Mean:", mean_sales)
print("Median:", median_sales)
print("Std Dev:", std_sales)

monthly_sales.plot(kind='bar', title="Monthly Sales")
plt.show()

top_customers.plot(kind='bar', title="Top Customers")
plt.show()

