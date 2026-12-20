
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 5
# Question Number: 5.1
# Program: Sales Data Cleaning and Aggregation

import pandas as pd
import os

script_folder = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(script_folder, "sales_data.csv")

# Read the sales data
sales_data = pd.read_csv(file_path)

print("ORIGINAL SALES DATA")
print(sales_data)

# Remove duplicate records
sales_data = sales_data.drop_duplicates()

# Handle missing values
sales_data["Product"] = sales_data["Product"].fillna("Unknown")
sales_data["Quantity"] = sales_data["Quantity"].fillna(0)
sales_data["Price"] = sales_data["Price"].fillna(
    sales_data["Price"].mean()
)

# Convert columns to numeric values
sales_data["Quantity"] = pd.to_numeric(
    sales_data["Quantity"], errors="coerce"
).fillna(0)

sales_data["Price"] = pd.to_numeric(
    sales_data["Price"], errors="coerce"
).fillna(0)

# Calculate total sales
sales_data["Total Sales"] = (
    sales_data["Quantity"] * sales_data["Price"]
)

print("\nCLEANED SALES DATA")
print(sales_data)

# Total sales
total_sales = sales_data["Total Sales"].sum()

# Average sales
average_sales = sales_data["Total Sales"].mean()

# Product-wise sales
product_sales = sales_data.groupby("Product")["Total Sales"].sum()

# Highest selling product
highest_product = product_sales.idxmax()

# Display results
print("\nSALES REPORT")
print("Total Sales:", total_sales)
print("Average Sales:", average_sales)

print("\nProduct-wise Sales:")
print(product_sales)

print("\nHighest Selling Product:", highest_product)

# Save cleaned data
output_path = os.path.join(
    script_folder, "cleaned_sales_data.csv"
)

sales_data.to_csv(output_path, index=False)

print("\nCleaned data saved successfully.")
