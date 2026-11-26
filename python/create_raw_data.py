import csv
import os


# Data folder ka path
data_folder = os.path.join(
    os.path.dirname(__file__),
    "../data"
)

# Agar data folder nahi hai to create karo
os.makedirs(data_folder, exist_ok=True)


# CSV file ka path
file_path = os.path.join(
    data_folder,
    "raw_sales.csv"
)


# Hamara sales data
sales_data = [
    ["2026-01-05", "Laptop", "Electronics", "North", 75000, 12000, 5],
    ["2026-01-10", "Mobile", "Electronics", "South", 50000, 8000, 10],
    ["2026-01-15", "Chair", "Furniture", "East", 18000, 4000, 12],
    ["2026-01-20", "Table", "Furniture", "West", 25000, 6000, 8],

    ["2026-02-03", "Headphones", "Electronics", "North", 15000, 3500, 20],
    ["2026-02-10", "Printer", "Electronics", "South", 30000, 7000, 6],
    ["2026-02-18", "Desk", "Furniture", "East", 22000, 5000, 7],
    ["2026-02-25", "Keyboard", "Electronics", "West", 10000, 2500, 15],

    ["2026-03-05", "Sofa", "Furniture", "North", 45000, 9000, 4],
    ["2026-03-12", "Monitor", "Electronics", "South", 35000, 7500, 9],
    ["2026-03-20", "Laptop", "Electronics", "East", 80000, 14000, 6],
    ["2026-03-28", "Chair", "Furniture", "West", 20000, 4500, 10],

    ["2026-04-05", "Mobile", "Electronics", "North", 55000, 9000, 11],
    ["2026-04-15", "Table", "Furniture", "South", 28000, 6500, 9],
    ["2026-04-25", "Monitor", "Electronics", "East", 40000, 8500, 10],

    ["2026-05-05", "Printer", "Electronics", "West", 32000, 7000, 7],
    ["2026-05-15", "Desk", "Furniture", "North", 24000, 5500, 8],
    ["2026-05-25", "Headphones", "Electronics", "South", 18000, 4200, 22],

    ["2026-06-05", "Sofa", "Furniture", "East", 48000, 9500, 5],
    ["2026-06-15", "Laptop", "Electronics", "West", 85000, 15000, 6]
]


# CSV file create karna
with open(
    file_path,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    # Column headings
    writer.writerow([
        "Date",
        "Product",
        "Category",
        "Region",
        "Sales",
        "Profit",
        "Quantity"
    ])

    # Sales data write karna
    writer.writerows(sales_data)


print("Raw sales CSV created successfully!")
print(file_path)