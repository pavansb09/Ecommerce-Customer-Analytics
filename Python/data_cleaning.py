import pandas as pd

# -----------------------------
# Step 1: Load the combined CSV
# -----------------------------
file_path = "../Dataset/online_retail_combined.csv"

df = pd.read_csv(file_path)

# -----------------------------
# Step 2: Display basic information
# -----------------------------
print("=" * 50)
print("Dataset Shape")
print("=" * 50)
print(df.shape)

print("\n")

print("=" * 50)
print("First 5 Rows")
print("=" * 50)
print(df.head())

# -----------------------------
# Step 3: Dataset Information
# -----------------------------
print("\n" + "=" * 50)
print("Dataset Information")
print("=" * 50)

df.info()

# -----------------------------
# Step 4: Missing Values
# -----------------------------
print("\n" + "=" * 50)
print("Missing Values")
print("=" * 50)

print(df.isnull().sum())

# -----------------------------
# Step 5: Check Duplicate Rows
# -----------------------------
print("\n" + "=" * 50)
print("Duplicate Records")
print("=" * 50)

duplicate_count = df.duplicated().sum()

print(f"Total Duplicate Rows: {duplicate_count}")

# -----------------------------
# Step 6: View Duplicate Records
# -----------------------------

duplicates = df[df.duplicated(keep=False)]

print("\n" + "=" * 50)
print("Sample Duplicate Records")
print("=" * 50)

print(duplicates.head(10))

# -----------------------------
# Step 7: Remove Duplicate Rows
# -----------------------------

rows_before = df.shape[0]

df = df.drop_duplicates()

rows_after = df.shape[0]

rows_removed = rows_before - rows_after

print("\n" + "=" * 50)
print("Duplicate Removal Summary")
print("=" * 50)

print(f"Rows Before : {rows_before}")
print(f"Rows After  : {rows_after}")
print(f"Removed     : {rows_removed}")

# -----------------------------
# Step 8: Convert InvoiceDate
# -----------------------------

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\n" + "=" * 50)
print("InvoiceDate Data Type")
print("=" * 50)

print(df["InvoiceDate"].dtype)

# -----------------------------
# Step 9: Create Date Features
# -----------------------------

df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["Month_Name"] = df["InvoiceDate"].dt.month_name()
df["Quarter"] = df["InvoiceDate"].dt.quarter
df["Day"] = df["InvoiceDate"].dt.day
df["Weekday"] = df["InvoiceDate"].dt.day_name()

print("\n" + "=" * 50)
print("New Date Columns")
print("=" * 50)

print(df[[
    "InvoiceDate",
    "Year",
    "Month",
    "Month_Name",
    "Quarter",
    "Day",
    "Weekday"
]].head())

# -----------------------------
# Step 10: Cancelled Invoices
# -----------------------------

cancelled_orders = df["Invoice"].astype(str).str.startswith("C").sum()

print("\n" + "=" * 50)
print("Cancelled Invoices")
print("=" * 50)

print(f"Total Cancelled Invoices: {cancelled_orders}")

# -----------------------------
# Step 11: Negative Quantities
# -----------------------------

negative_quantity = (df["Quantity"] < 0).sum()

print("\n" + "=" * 50)
print("Negative Quantities")
print("=" * 50)

print(f"Rows with Negative Quantity: {negative_quantity}")

# -----------------------------
# Step 12: Zero or Negative Price
# -----------------------------

zero_price = (df["Price"] <= 0).sum()

print("\n" + "=" * 50)
print("Zero or Negative Prices")
print("=" * 50)

print(f"Rows with Price <= 0: {zero_price}")

# -----------------------------
# Step 12: Zero or Negative Price
# -----------------------------

zero_price = (df["Price"] <= 0).sum()

print("\n" + "=" * 50)
print("Zero or Negative Prices")
print("=" * 50)

print(f"Rows with Price <= 0: {zero_price}")

# -----------------------------
# Step 13: Create Sales Dataset
# -----------------------------

sales_df = df.copy()

print("\n" + "=" * 50)
print("Sales Dataset Created")
print("=" * 50)

print(f"Rows: {sales_df.shape[0]}")

# Remove cancelled invoices
sales_df = sales_df[
    ~sales_df["Invoice"].astype(str).str.startswith("C")
]

print(f"Rows after removing cancelled invoices: {sales_df.shape[0]}")

sales_df = sales_df[
    sales_df["Quantity"] > 0
]

print(f"Rows after removing negative quantities: {sales_df.shape[0]}")

sales_df = sales_df[
    sales_df["Price"] > 0
]

print(f"Rows after removing zero-price records: {sales_df.shape[0]}")

sales_df["Revenue"] = (
    sales_df["Quantity"] * sales_df["Price"]
)

output_path = "../Dataset/online_retail_sales.csv"

sales_df.to_csv(
    output_path,
    index=False
)

print("\nSales dataset saved successfully!")
print(f"Final Shape: {sales_df.shape}")