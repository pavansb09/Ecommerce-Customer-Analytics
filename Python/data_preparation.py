import pandas as pd

# -----------------------------
# Step 1: Define the Excel file path
# -----------------------------
file_path = "../Dataset/online_retail_II.xlsx"

# -----------------------------
# Step 2: Read both worksheets
# -----------------------------
df_2009 = pd.read_excel(
    file_path,
    sheet_name="Year 2009-2010"
)

df_2010 = pd.read_excel(
    file_path,
    sheet_name="Year 2010-2011"
)

# -----------------------------
# Step 3: Display basic information
# -----------------------------
print("=" * 50)
print("2009-2010 Dataset")
print("=" * 50)

print(df_2009.head())

print("\nShape:", df_2009.shape)

print("\n")

print("=" * 50)
print("2010-2011 Dataset")
print("=" * 50)

print(df_2010.head())

print("\nShape:", df_2010.shape)

print("\n2009 Columns:")
print(df_2009.columns.tolist())

print("\n2010 Columns:")
print(df_2010.columns.tolist())

# -----------------------------
# Standardize Column Names
# -----------------------------

# Remove extra spaces and dots from column names
df_2009.columns = df_2009.columns.str.strip().str.replace(".", "", regex=False)
df_2010.columns = df_2010.columns.str.strip().str.replace(".", "", regex=False)

print("\nUpdated 2009 Columns:")
print(df_2009.columns.tolist())

print("\nUpdated 2010 Columns:")
print(df_2010.columns.tolist())

# -----------------------------
# Combine both datasets
# -----------------------------
combined_df = pd.concat(
    [df_2009, df_2010],
    ignore_index=True
)

print("\nCombined Dataset Shape:")
print(combined_df.shape)

# -----------------------------
# Save the combined dataset
# -----------------------------
output_path = "../Dataset/online_retail_combined.csv"

combined_df.to_csv(
    output_path,
    index=False
)

print("\nCombined dataset saved successfully!")
print(f"File saved at: {output_path}")