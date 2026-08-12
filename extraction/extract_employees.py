import oracledb
import csv
import os
from dotenv import load_dotenv

load_dotenv()

TABLES = [
    "employees",
    "departments",
    "jobs",
    "locations",
    "job_history",
    "countries",
    "regions",
]

connection = oracledb.connect(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=f"{os.getenv('ORACLE_HOST')}:{os.getenv('ORACLE_PORT')}/{os.getenv('ORACLE_SERVICE')}"
)

for table in TABLES:
    cursor = connection.cursor()
    cursor.execute(f"SELECT * FROM system.{table}")

    columns = [col[0] for col in cursor.description]

    output_path = f"extraction/{table}.csv"
    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(cursor.fetchall())

    print(f"Extracted {cursor.rowcount} rows from {table} to {output_path}")
    cursor.close()

connection.close()
print("Done.")