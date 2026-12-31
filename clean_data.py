import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("data/retail_sales.csv")

print("ORIGINAL DATASET")
print("Shape:", df.shape)

# 1. Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 2. Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# 3. Remove duplicates
df = df.drop_duplicates()

# 4. Handle missing numerical values
numeric_columns = df.select_dtypes(
    include=np.number
).columns

for column in numeric_columns:
    df[column] = df[column].fillna(
        df[column].median()
    )

# 5. Handle missing categorical values
categorical_columns = df.select_dtypes(
    include="object"
).columns

for column in categorical_columns:
    if df[column].isnull().sum() > 0:
        df[column] = df[column].fillna(
            df[column].mode()[0]
        )

# 6. Convert date column
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"]
)

# 7. Save cleaned dataset
df.to_csv(
    "data/cleaned_retail_sales.csv",
    index=False
)

# 8. Display results
print("\nDATA CLEANING COMPLETED!")

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nCleaned Dataset Preview:")
print(df.head())

print("\nCleaned dataset saved successfully!")