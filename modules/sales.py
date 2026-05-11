# -*- coding: utf-8 -*-
"""
Created on Sat May  9 19:03:31 2026

@author: ADMIN
"""

import pandas as pd

# Load sales dataset
sales_df = pd.read_csv(r"C:\Users\ADMIN\Desktop\project\business_automation_suite\sales.csv")

# Display first 5 rows
print("\nSales Dataset:\n")
print(sales_df.head())
# Create Revenue Column
sales_df["Revenue"] = sales_df["Quantity"] * sales_df["Price"]


# Calculate Total Revenue
total_revenue = sales_df["Revenue"].sum()


# Display Dataset
print("\nSales Dataset:\n")
print(sales_df.head())


# Display Total Revenue
print("\nTotal Revenue:", total_revenue)

import pandas as pd

# Load sales dataset
sales_df = pd.read_csv("sales.csv")


# Revenue Column
sales_df["Revenue"] = sales_df["Quantity"] * sales_df["Price"]


# Cost Column
sales_df["Total_Cost"] = sales_df["Quantity"] * sales_df["Cost"]


# Profit Column
sales_df["Profit"] = sales_df["Revenue"] - sales_df["Total_Cost"]


# Total Revenue
total_revenue = sales_df["Revenue"].sum()


# Total Profit
total_profit = sales_df["Profit"].sum()


# Display Dataset
print("\nSales Dataset:\n")
print(sales_df.head())


# Display Metrics
print("\nTotal Revenue:", total_revenue)
print("Total Profit:", total_profit)

# Best Selling Product
best_product = sales_df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

print("\nBest Selling Products:\n")
print(best_product)

# Tax Calculation (18%)
sales_df["Tax"] = sales_df["Profit"] * 0.18

# Total Tax
total_tax = sales_df["Tax"].sum()

print("\nTotal Tax:", total_tax)
import matplotlib.pyplot as plt
# Product-wise Sales
product_sales = sales_df.groupby("Product")["Revenue"].sum()

# Bar Chart
plt.figure(figsize=(10, 5))

plt.bar(product_sales.index, product_sales.values)

plt.title("Product Wise Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.show()
# Category-wise Revenue
category_sales = sales_df.groupby("Category")["Revenue"].sum()

# Pie Chart
plt.figure(figsize=(8, 8))

plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%"
)

plt.title("Category Wise Revenue Contribution")

plt.show()
# Convert date column into datetime
sales_df["Order_Date"] = pd.to_datetime(sales_df["Order_Date"])

# Extract Month
sales_df["Month"] = sales_df["Order_Date"].dt.month_name()

# Monthly Revenue
monthly_sales = sales_df.groupby("Month")["Revenue"].sum()

print("\nMonthly Revenue Report:\n")
print(monthly_sales)
# Convert monthly report into DataFrame
monthly_report = monthly_sales.reset_index()

# Rename columns
monthly_report.columns = ["Month", "Revenue"]

# Save report into Excel
monthly_report.to_excel(r"C:\Users\ADMIN\Desktop\project\business_automation_suite\reports\monthly_sales_report.xlsx", index=False)

print("\nMonthly Sales Report Saved Successfully!")