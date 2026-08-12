from google.cloud import bigquery
import os
from dotenv import load_dotenv

load_dotenv()

client = bigquery.Client.from_service_account_json(
    os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
)

project = os.getenv("BIGQUERY_PROJECT")
dataset = os.getenv("BIGQUERY_DATASET")

TABLES = [
    "employees",
    "departments",
    "jobs",
    "locations",
    "job_history",
    "countries",
    "regions",
]

for table in TABLES:
    csv_path = f"extraction/{table}.csv"
    table_id = f"{project}.{dataset}.{table}"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition="WRITE_TRUNCATE",
    )

    with open(csv_path, "rb") as source_file:
        load_job = client.load_table_from_file(source_file, table_id, job_config=job_config)

    load_job.result()

    table_ref = client.get_table(table_id)
    print(f"Loaded {table_ref.num_rows} rows into {table_id}")

print("Done.")