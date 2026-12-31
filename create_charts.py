
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_retail_sales.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Chart design
sns.set_theme(style="whitegrid")

print("Creating EDA Charts...")

# 1. Pie Chart
plt.figure(figsize=(8, 6))
df.groupby("Category")["Sales"].sum().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Sales Distribution by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/01_pie_chart.png")
plt.close()

# 2. Histogram
plt.figure(figsize=(8, 6))
sns.histplot(df["Sales"], bins=30, kde=True)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("charts/02_histogram.png")
plt.close()

# 3. Line Chart
monthly_sales = (
    df.set_index("Order_Date")["Sales"]
    .resample("ME").sum()
)

plt.figure(figsize=(10, 6))
plt.plot(monthly_sales.index, monthly_sales.values)
plt.title("Monthly Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/03_line_chart.png")
plt.close()

# 4. Bar Chart
plt.figure(figsize=(8, 6))
sns.barplot(
    data=df, x="Category", y="Sales",
    estimator="sum", errorbar=None
)
plt.title("Total Sales by Category")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/04_bar_chart.png")
plt.close()

# 5. Scatter Plot
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=df, x="Quantity", y="Sales",
    hue="Category"
)
plt.title("Quantity vs Sales")
plt.tight_layout()
plt.savefig("charts/05_scatter_plot.png")
plt.close()

# 6. Box Plot
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x="Category", y="Sales")
plt.title("Sales Distribution by Category")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/06_box_plot.png")
plt.close()

# 7. Heatmap
plt.figure(figsize=(10, 7))
correlation = df.select_dtypes(
    include="number"
).corr()

sns.heatmap(
    correlation, annot=True,
    cmap="coolwarm", fmt=".2f"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("charts/07_heatmap.png")
plt.close()

# 8. Area Chart
plt.figure(figsize=(10, 6))
plt.fill_between(
    monthly_sales.index,
    monthly_sales.values,
    alpha=0.5
)
plt.plot(monthly_sales.index, monthly_sales.values)
plt.title("Monthly Sales Area Chart")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/08_area_chart.png")
plt.close()

# 9. Count Plot
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x="Category")
plt.title("Number of Orders by Category")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/09_count_plot.png")
plt.close()

# 10. Violin Plot
plt.figure(figsize=(9, 6))
sns.violinplot(data=df, x="Category", y="Sales")
plt.title("Sales Distribution Violin Plot")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/10_violin_plot.png")
plt.close()

print("\nSUCCESS! All 10 charts created.")
print("Check your charts folder.")

