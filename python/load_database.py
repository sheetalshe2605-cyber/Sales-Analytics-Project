import pandas as pd
import sqlite3
import os


# Data folder
data_folder = os.path.join(
    os.path.dirname(__file__),
    "../data"
)

os.makedirs(data_folder, exist_ok=True)


# Clean CSV
csv_file = os.path.join(
    data_folder,
    "clean_sales.csv"
)


# Database
database_file = os.path.join(
    data_folder,
    "sales.db"
)


# CSV read karo
df = pd.read_csv(csv_file)


# SQLite database connection
connection = sqlite3.connect(database_file)


# Data ko sales table me save karo
df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)


# Connection close
connection.close()


print("SQLite database created successfully!")
print("Sales table created successfully!")
print("Database:", database_file)