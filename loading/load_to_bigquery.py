from google.cloud import bigquery
import csv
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

BATCH_SIZE = 1000

for table in TABLES:
    csv_path = f"extraction/{table}.csv"
    table_id = f"{project}.{dataset}.{table}"

    with open(csv_path, newline="") as f:
        reader = csv.reader(f)
        header = next(reader)

        batch = []
        batch_num = 0
        total_rows = 0

        for i, row in enumerate(reader):
            batch.append(row)

            if len(batch) >= BATCH_SIZE:
                batch_num += 1
                job_config = bigquery.LoadJobConfig(
                    source_format=bigquery.SourceFormat.CSV,
                    autodetect=True,
                    write_disposition="WRITE_TRUNCATE" if batch_num == 1 else "WRITE_APPEND",
                )

                import io
                buffer = io.StringIO()
                writer = csv.writer(buffer)
                writer.writerow(header)
                writer.writerows(batch)
                buffer.seek(0)

                load_job = client.load_table_from_file(
                    io.BytesIO(buffer.getvalue().encode("utf-8")),
                    table_id,
                    job_config=job_config
                )
                load_job.result()
                total_rows += len(batch)
                batch = []

        # Handle remaining rows (last partial batch)
        if batch:
            batch_num += 1
            job_config = bigquery.LoadJobConfig(
                source_format=bigquery.SourceFormat.CSV,
                autodetect=True,
                write_disposition="WRITE_TRUNCATE" if batch_num == 1 else "WRITE_APPEND",
            )

            import io
            buffer = io.StringIO()
            writer = csv.writer(buffer)
            writer.writerow(header)
            writer.writerows(batch)
            buffer.seek(0)

            load_job = client.load_table_from_file(
                io.BytesIO(buffer.getvalue().encode("utf-8")),
                table_id,
                job_config=job_config
            )
            load_job.result()
            total_rows += len(batch)

    table_ref = client.get_table(table_id)
    print(f"Loaded {total_rows} rows into {table_id} in {batch_num} batch(es), table now has {table_ref.num_rows} rows")

print("Done.")
