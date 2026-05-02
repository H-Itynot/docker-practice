import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("data.csv")
print("=== RAW DATA ===")
print(df)

# Clean: drop rows where region is missing
df = df.dropna(subset=["region"])

# Clean: fill missing revenue with 0
df["revenue"] = df["revenue"].fillna(0)

# Convert date
df["date"] = pd.to_datetime(df["date"])

print("\n=== CLEANED DATA ===")
print(df)

# Analysis
print("\n=== KEY STATS ===")
print(f"Total revenue: ${df['revenue'].sum():,.2f}")
print(f"Average revenue per sale: ${df['revenue'].mean():,.2f}")

print("\n--- Revenue by Region ---")
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))

print("\n--- Revenue by Category ---")
print(df.groupby("category")["revenue"].mean().round(2))

# Outlier detection
mean = df["revenue"].mean()
std = df["revenue"].std()
outliers = df[np.abs(df["revenue"] - mean) > 1.5 * std]
print(f"\n--- Outliers (beyond 1.5 std) ---")
print(outliers[["date", "region", "revenue"]])