.PHONY: up down extract load dbt-run dbt-debug shell

# Start Oracle database
up:
	docker start oracle-free

# Stop Oracle database
down:
	docker stop oracle-free

# Extract data from Oracle to CSV
extract:
	docker run --rm --network container:oracle-free --env-file .env -v $(PWD):/app oracle-to-bigquery-migration-python-app python3 extraction/extract_all_tables.py

# Load CSV data into BigQuery
load:
	docker run --rm --network container:oracle-free --env-file .env -v $(PWD):/app oracle-to-bigquery-migration-python-app python3 loading/load_to_bigquery.py

# Run dbt transformations
dbt-run:
	docker run --rm -it --network container:oracle-free -v $(PWD):/app -v ~/.dbt:/root/.dbt -w /app/transformation oracle-to-bigquery-migration-python-app dbt run

# Test dbt connection
dbt-debug:
	docker run --rm -it --network container:oracle-free -v $(PWD):/app -v ~/.dbt:/root/.dbt -w /app/transformation oracle-to-bigquery-migration-python-app dbt debug

# Open a shell inside the python container (for debugging)
shell:
	docker run --rm -it --network container:oracle-free -v $(PWD):/app -v ~/.dbt:/root/.dbt -w /app oracle-to-bigquery-migration-python-app bash
