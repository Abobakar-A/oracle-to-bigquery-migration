import oracledb
import csv
import os
from dotenv import load_dotenv

# Load credentials from .env file
load_dotenv()

# Connect to Oracle
connection = oracledb.connect(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=f"{os.getenv('ORACLE_HOST')}:{os.getenv('ORACLE_PORT')}/{os.getenv('ORACLE_SERVICE')}"
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM system.employees")

# Get column names
columns = [col[0] for col in cursor.description]

# Write to CSV
output_path = "extraction/employees.csv"
with open(output_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    writer.writerows(cursor.fetchall())

print(f"Extracted {cursor.rowcount} rows to {output_path}")

cursor.close()
connection.close()