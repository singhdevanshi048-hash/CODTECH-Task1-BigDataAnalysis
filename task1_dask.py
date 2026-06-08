import dask.dataframe as dd
import matplotlib.pyplot as plt

# Load Dataset
df = dd.read_csv("amazon_sales.csv")

print("=" * 60)
print("AMAZON SALES DATA ANALYSIS USING DASK")
print("=" * 60)

# Dataset Information
print("\nTotal Rows:")
print(df.shape[0].compute())

print("\nTotal Columns:")
print(len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum().compute())

# Data Types
print("\nData Types:")
print(df.dtypes)

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe().compute())

# Revenue Analysis
total_revenue = df["TotalAmount"].sum().compute()
average_order = df["TotalAmount"].mean().compute()
max_order = df["TotalAmount"].max().compute()

print("\nTotal Revenue:")
print(total_revenue)

print("\nAverage Order Value:")
print(average_order)

print("\nMaximum Order Value:")
print(max_order)

# Category Wise Revenue
print("\nTop Categories By Revenue:")

category_sales = (
    df.groupby("Category")["TotalAmount"]
      .sum()
      .compute()
      .sort_values(ascending=False)
)

print(category_sales.head())

# Country Wise Revenue
print("\nCountry Wise Revenue:")

country_sales = (
    df.groupby("Country")["TotalAmount"]
      .sum()
      .compute()
      .sort_values(ascending=False)
)

print(country_sales)

# Top 10 Orders
print("\nTop 10 Highest Orders:")

top_orders = (
    df.nlargest(10, "TotalAmount")
      .compute()
)

print(top_orders[["OrderID", "CustomerName", "Category", "TotalAmount"]])

# ==========================
# GRAPH 1 : CATEGORY REVENUE
# ==========================

plt.figure(figsize=(8, 5))

category_sales.head(5).plot(kind="bar")

plt.title("Top 5 Categories by Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig("category_revenue.png")

print("\nCategory Revenue Graph Saved")

plt.show()

# ==========================
# GRAPH 2 : COUNTRY REVENUE
# ==========================

plt.figure(figsize=(8, 5))

country_sales.plot(kind="bar")

plt.title("Country Wise Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig("country_revenue.png")

print("Country Revenue Graph Saved")

plt.show()

print("\nAnalysis Completed Successfully")