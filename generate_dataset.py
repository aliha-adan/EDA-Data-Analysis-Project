import pandas as pd
import numpy as np

# Reproducible dataset
np.random.seed(42)

# Number of records
rows = 1500

# Generate dataset
data = {

    "Order_ID": range(1001, 1001 + rows),

    "Order_Date": pd.date_range(
        start="2024-01-01",
        periods=rows,
        freq="D"
    ),

    "Category": np.random.choice(
        ["Electronics", "Clothing", "Furniture",
         "Beauty", "Sports"],
        rows
    ),

    "Product": np.random.choice(
        ["Laptop", "Shirt", "Chair", "Shoes",
         "Watch", "Phone", "Table", "Headphones"],
        rows
    ),

    "Region": np.random.choice(
        ["North", "South", "East", "West"],
        rows
    ),

    "City": np.random.choice(
        ["Lahore", "Karachi", "Islamabad",
         "Multan", "Peshawar"],
        rows
    ),

    "Quantity": np.random.randint(1, 15, rows),

    "Unit_Price": np.random.randint(500, 50000, rows),

    "Discount": np.random.choice(
        [0, 5, 10, 15, 20],
        rows
    ),

    "Payment_Method": np.random.choice(
        ["Cash", "Card", "Online", "Bank Transfer"],
        rows
    ),

    "Customer_Segment": np.random.choice(
        ["Regular", "Premium", "New"],
        rows
    )
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate sales
df["Sales"] = (
    df["Quantity"] *
    df["Unit_Price"] *
    (1 - df["Discount"] / 100)
)

# Calculate profit
df["Profit"] = df["Sales"] * np.random.uniform(
    0.05, 0.30, rows
)

# Add some missing values for EDA practice
df.loc[10:19, "City"] = np.nan
df.loc[30:39, "Discount"] = np.nan

# Save dataset
df.to_csv("data/retail_sales.csv", index=False)

print("Dataset created successfully!")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())