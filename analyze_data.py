
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/cleaned_retail_sales.csv")

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS REPORT")
print("=" * 50)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 2. Descriptive statistics
print("\n2. DESCRIPTIVE STATISTICS")
print(df.describe())

# 3. Missing values analysis
print("\n3. MISSING VALUES")
print(df.isnull().sum())

# 4. Category-wise sales
print("\n4. CATEGORY-WISE SALES")
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales.sort_values(ascending=False))

# 5. Region-wise sales
print("\n5. REGION-WISE SALES")
region_sales = df.groupby("Region")["Sales"].sum()
print(region_sales.sort_values(ascending=False))

# 6. Top-selling products
print("\n6. TOP 5 PRODUCTS")
product_sales = df.groupby("Product")["Sales"].sum()
print(product_sales.sort_values(ascending=False).head(5))

# 7. Total business KPIs
print("\n7. BUSINESS KPIs")
print("Total Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
print("Average Sales:", round(df["Sales"].mean(), 2))
print("Total Orders:", df["Order_ID"].nunique())

# 8. Save analysis reports
df.describe().to_csv("output/descriptive_statistics.csv")

category_sales.to_csv("output/category_sales.csv")
region_sales.to_csv("output/region_sales.csv")
product_sales.to_csv("output/product_sales.csv")

print("\n" + "=" * 50)
print("EDA ANALYSIS COMPLETED SUCCESSFULLY!")
print("Reports saved in output folder.")
print("=" * 50)
