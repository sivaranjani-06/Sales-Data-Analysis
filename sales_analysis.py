import pandas as pd
import matplotlib.pyplot as plt

# Read CSV
df = pd.read_csv("sales.csv")

print("Original Data")
print(df)

# Check missing values
print("\nMissing Values")
print(df.isnull().sum())

# Clean missing values
df = df.fillna(0)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Create Month column
df["Month"] = df["Date"].dt.month_name()

# Monthly Sales
monthly_sales = df.groupby("Month")["Sales"].sum()

# Top Products
top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

# Sales by City
city_sales = df.groupby("City")["Sales"].sum()

print("\nMonthly Sales")
print(monthly_sales)

print("\nTop Products")
print(top_products)

print("\nSales by City")
print(city_sales)

# Chart 1
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Chart 2
city_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by City")
plt.ylabel("")
plt.show()