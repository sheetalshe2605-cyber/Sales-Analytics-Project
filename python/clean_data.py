import pandas as pd
import os


# Data folder
data_folder = os.path.join(
    os.path.dirname(__file__),
    "../data"
)


# Input aur output files
input_file = os.path.join(
    data_folder,
    "raw_sales.csv"
)

output_file = os.path.join(
    data_folder,
    "clean_sales.csv"
)


# CSV read karo
df = pd.read_csv(input_file)

print("Original Rows:", len(df))


# Duplicate rows remove karo
df = df.drop_duplicates()


# Date ko proper date format me convert karo
df["Date"] = pd.to_datetime(df["Date"])


# Missing values ko 0 se replace karo
df["Sales"] = df["Sales"].fillna(0)
df["Profit"] = df["Profit"].fillna(0)
df["Quantity"] = df["Quantity"].fillna(0)


# Profit Margin calculate karo
df["Profit_Margin"] = (
    df["Profit"] / df["Sales"] * 100
).round(2)


# Clean data save karo
df.to_csv(
    output_file,
    index=False
)


print("Cleaning completed!")
print("Clean Rows:", len(df))
print("Clean CSV created successfully!")