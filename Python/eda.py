import pandas as pd
import matplotlib.pyplot as plt
# -----------------------------------
# Load Cleaned Dataset
# -----------------------------------

df = pd.read_csv(
    "../Dataset/online_retail_sales.csv",
    dtype={"Invoice": str},
    low_memory=False,
    parse_dates=["InvoiceDate"]
)

print("=" * 50)
print("Dataset Loaded Successfully")
print("=" * 50)

print(df.head())

print("\nShape:", df.shape)


# -----------------------------------
# Dataset Information
# -----------------------------------

print("\n" + "=" * 50)
print("Dataset Information")
print("=" * 50)

print(df.info())

# -----------------------------------
# Summary Statistics
# -----------------------------------

print("\n" + "=" * 50)
print("Numerical Summary")
print("=" * 50)

print(df.describe())

# -----------------------------------
# Categorical Summary
# -----------------------------------

print("\n" + "=" * 50)
print("Categorical Summary")
print("=" * 50)

print(df.describe(include="object"))


# -----------------------------------
# Business KPIs
# -----------------------------------

total_revenue = df["Revenue"].sum()

total_orders = df["Invoice"].nunique()

total_customers = df["Customer ID"].nunique()

total_products_sold = df["Quantity"].sum()

average_order_value = total_revenue / total_orders

average_customer_spend = total_revenue / total_customers

print("\n" + "=" * 50)
print("Business KPIs")
print("=" * 50)

print(f"Total Revenue           : ${total_revenue:,.2f}")
print(f"Total Orders            : {total_orders:,}")
print(f"Total Customers         : {total_customers:,}")
print(f"Products Sold           : {total_products_sold:,}")
print(f"Average Order Value     : ${average_order_value:,.2f}")
print(f"Average Customer Spend  : ${average_customer_spend:,.2f}")

# -----------------------------------
# Monthly Revenue Trend
# -----------------------------------

monthly_revenue = (
    df.groupby(["Year", "Month"])["Revenue"]
      .sum()
      .reset_index()
)

print("\n" + "=" * 50)
print("Monthly Revenue")
print("=" * 50)

print(monthly_revenue)

plt.figure(figsize=(12, 6))

plt.plot(
    range(len(monthly_revenue)),
    monthly_revenue["Revenue"],
    marker="o"
)

labels = (
    monthly_revenue["Year"].astype(str)
    + "-"
    + monthly_revenue["Month"].astype(str)
)

plt.xticks(
    range(len(monthly_revenue)),
    labels,
    rotation=45
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.grid(True)

plt.tight_layout()

plt.savefig("../Images/monthly_revenue_trend.png")

plt.show()

# =====================================
# Top 10 Products by Revenue
# =====================================

top_products = (
    df.groupby("Description")["Revenue"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\n" + "="*50)
print("Top 10 Products")
print("="*50)

print(top_products)


plt.figure(figsize=(12,6))

plt.bar(top_products.index, top_products.values)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("../Images/top_products.png")

plt.show()

# =====================================
# Top 10 Countries by Revenue
# =====================================

country_sales = (
    df.groupby("Country")["Revenue"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\n" + "="*50)
print("Top 10 Countries")
print("="*50)

print(country_sales)

country_sales = country_sales.sort_values()

plt.figure(figsize=(10,6))

plt.barh(country_sales.index, country_sales.values)

for i, value in enumerate(country_sales.values):
    plt.text(value, i, f"${value:,.0f}", va="center", fontsize=9)

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig("../Images/top_countries.png")

plt.show()

# =====================================
# Top 10 Customers by Revenue
# =====================================

top_customers = (
    df.groupby("Customer ID")["Revenue"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\n" + "="*50)
print("Top 10 Customers")
print("="*50)

print(top_customers)


plt.figure(figsize=(10,6))

plt.barh(
    top_customers.index.astype(str),
    top_customers.values
)

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Customer ID")

plt.tight_layout()

plt.savefig("../Images/top_customers.png")

plt.show()

# ==================================================
# Sales by Weekday
# ==================================================

weekday_sales = (
    df.groupby("Weekday")["Revenue"]
    .sum()
    .reindex([
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ])
)

print("=" * 50)
print("Sales by Weekday")
print("=" * 50)
print(weekday_sales)

plt.figure(figsize=(8,5))
weekday_sales.plot(kind="bar")
plt.title("Revenue by Weekday")
plt.xlabel("Weekday")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("../Images/weekday_sales.png", dpi=300, bbox_inches="tight")
plt.show()

# ==================================================
# Sales by Quarter
# ==================================================

quarter_sales = df.groupby("Quarter")["Revenue"].sum()

print("=" * 50)
print("Sales by Quarter")
print("=" * 50)
print(quarter_sales)

plt.figure(figsize=(6,4))
quarter_sales.plot(kind="bar")
plt.title("Revenue by Quarter")
plt.xlabel("Quarter")
plt.ylabel("Revenue")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("../Images/quarter_sales.png", dpi=300, bbox_inches="tight")
plt.show()  

# ==================================================
# Top Products by Quantity
# ==================================================

top_quantity = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("=" * 50)
print("Top Products by Quantity")
print("=" * 50)
print(top_quantity)

plt.figure(figsize=(10,5))
top_quantity.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Quantity Sold")
plt.xlabel("Quantity")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("../Images/top_products_by_quantity.png", dpi=300, bbox_inches="tight")                                     
plt.show()

# ==================================================
# Revenue Distribution
# ==================================================

plt.figure(figsize=(8,5))
plt.hist(df["Revenue"], bins=50)
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("../Images/revenue_distribution.png", dpi=300, bbox_inches="tight") 
plt.show()

# ==================================================
# Quantity Boxplot
# ==================================================

plt.figure(figsize=(6,4))
plt.boxplot(df["Quantity"])
plt.title("Quantity Boxplot")
plt.ylabel("Quantity")
plt.tight_layout()
plt.show()

# ==================================================
# Price Boxplot
# ==================================================

plt.figure(figsize=(6,4))
plt.boxplot(df["Price"])
plt.title("Price Boxplot")
plt.ylabel("Price")
plt.tight_layout()
plt.show()

import seaborn as sns

corr = df[["Quantity", "Price", "Revenue"]].corr()

plt.figure(figsize=(6,4))
sns.heatmap(corr, annot=True, cmap="Blues")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

print("="*50)
print("Missing Values")
print("="*50)

print(df.isnull().sum())

print("="*50)
print("Duplicate Rows")
print("="*50)

print(df.duplicated().sum())

print("="*50)
print("Returned Orders")
print("="*50)

print(df[df["Quantity"]<0].shape[0])

plt.figure(figsize=(6,4))

sns.heatmap(
    df[["Quantity","Price","Revenue"]].corr(),
    annot=True,
    cmap="Blues"
)

plt.title("Correlation Matrix")
plt.show()



plt.figure(figsize=(6,4))

sns.heatmap(
    df[["Quantity","Price","Revenue"]].corr(),
    annot=True,
    cmap="Blues"
)

plt.title("Correlation Matrix")
plt.show()

plt.savefig("../Images/monthly_revenue.png", dpi=300, bbox_inches="tight")

top_orders = df.groupby("Description")["Invoice"].nunique().sort_values(ascending=False).head(10)

monthly_orders = df.groupby(["Year","Month"])["Invoice"].nunique()

df.groupby("Customer ID")["Invoice"].nunique()


df.sample(200000, random_state=42).to_csv(
    "../Dataset/online_retail_sales_sql_200k.csv",
    index=False
)