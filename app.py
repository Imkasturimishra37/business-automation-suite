# -*- coding: utf-8 -*-
"""
Created on Sat May  9 18:35:53 2026

@author: ADMIN
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Title
st.title("Business Automation Suite")

# Sidebar
st.sidebar.title("Navigation")

option = st.sidebar.selectbox(
    "Select Module",
    [
        "Home",
        "Employee Management",
        "Sales Dashboard",
        "Invoice Generator",
        "Email Automation"
    ]
)

# Home Page
if option == "Home":
    
    
    st.header("Welcome to Business Automation Suite")
    
    st.write("Automate business operations using Python.")
    

# Employee Management
elif option == "Employee Management":

    st.header("Employee Management System")

    # Load Employee Dataset
    emp_df = pd.read_csv("employees.csv")

    # Show Dataset
    st.dataframe(emp_df)
    
# Sales Dashboard
elif option == "Sales Dashboard":

    st.header("Sales Dashboard")

    # Load Sales Dataset
    sales_df = pd.read_csv("sales.csv")

    # Revenue Column
    sales_df["Revenue"] = sales_df["Quantity"] * sales_df["Price"]

    # Profit Column
    sales_df["Profit"] = (
        sales_df["Revenue"] -
        (sales_df["Quantity"] * sales_df["Cost"])
    )

    # Total Revenue
    total_revenue = sales_df["Revenue"].sum()

    # Total Profit
    total_profit = sales_df["Profit"].sum()

    # Display Metrics
    st.subheader("Business Metrics")

    st.write(f"Total Revenue: ₹ {total_revenue}")
    st.write(f"Total Profit: ₹ {total_profit}")

    # Show Dataset
    st.subheader("Sales Data")

    st.dataframe(sales_df)
    # Product-wise Revenue
    product_sales = sales_df.groupby("Product")["Revenue"].sum()

    # Bar Chart
    st.subheader("Product Wise Revenue")

    st.bar_chart(product_sales)
    # Category-wise Revenue
    category_sales = sales_df.groupby("Category")["Revenue"].sum()

    # Pie Chart
    fig, ax = plt.subplots()

    ax.pie(
        category_sales.values,
        labels=category_sales.index,
        autopct="%1.1f%%"
    )

    ax.set_title("Category Wise Revenue")

    # Show Pie Chart
    st.pyplot(fig)

# Invoice Generator
elif option == "Invoice Generator":

    st.header("Invoice Generator")

    st.write("PDF Invoice Generator Module")

    st.success("Invoice module created successfully!")


# Email Automation
elif option == "Email Automation":

    st.header("Email Automation")

    st.write("Automated Email Sending Module")

    st.success("Email automation module working successfully!")
