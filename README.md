# Airflow + dbt Warehouse Pipeline

An end-to-end Data Engineering ELT (Extract, Load, Transform) pipeline orchestrating data ingestion, warehouse modeling, and rigorous data quality testing using Apache Airflow, dbt (data build tool), and PostgreSQL.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Airflow-Orchestration-017CEE?logo=apacheairflow&logoColor=white)
![dbt](https://img.shields.io/badge/dbt-Data_Transformation-FF694B?logo=dbt&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Data_Warehouse-336791?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)

---

## Architecture & Workflow

The architecture mimics a modern data stack running entirely locally within Docker:

1. **Extract & Load**: An Airflow Python task reads raw CSV datasets (`users` and `orders`) and loads them into a `raw` schema in the PostgreSQL data warehouse.
2. **Transform (dbt)**: 
   - **Staging (`stg_`)**: Cleanses and renames raw data.
   - **Core (`dim_`, `fct_`)**: Builds dimension and fact tables by joining staged models.
   - **Gold (`sales_summary`)**: Aggregates business-level metrics for BI reporting.
3. **Data Quality Assurance (QA)**: `dbt test` runs natively in the DAG, validating column uniqueness, not-null constraints, and referential integrity between tables.
4. **Exception Handling**: If validation fails, the Airflow DAG halts immediately, preventing bad data from circulating to downstream dashboards.

---

## Quick Start (Local Deployment)

### Prerequisites
- Docker and Docker Compose installed.

### Spin up the ELT Stack

1. Clone the repository:
   ```bash
   git clone https://github.com/YashShevkar30/airflow-dbt-pipeline.git
   cd airflow-dbt-pipeline
   ```

2. Start the services using Docker Compose:
   ```bash
   docker compose up -d
   ```
   *This single command builds a custom Airflow image pre-installed with `dbt-postgres` and standing up a local Postgres warehouse.*

3. Monitor the initialization. Airflow database migrations take about a minute:
   ```bash
   docker compose logs -f airflow-init
   ```

4. Access the Airflow Web UI:
   - URL: `http://localhost:8080`
   - Login: `admin` / `admin`

### Run the Pipeline

1. In the Airflow UI, locate the `elt_pipeline_dbt` DAG.
2. Toggle it **ON** (unpause).
3. Trigger the DAG manually by clicking the "Play" button.
4. Monitor the execution graphically as it moves through: `ingest_raw_data` → `dbt_deps` → `dbt_run_models` → `dbt_test_quality`.

---

## Directory Structure

- `dags/elt_pipeline.py`: The Airflow DAG definition orchestrating the flow.
- `dbt_warehouse/`: The complete dbt project.
  - `models/staging`: Raw view definitions and quality constraints (`schema.yml`).
  - `models/core`: Fact and Dimension tables.
  - `models/gold`: Aggreated BI tables.
  - `dbt_project.yml` & `profiles.yml`: Postgres configuration for dbt.
- `scripts/init_db.sql`: Database initialization script for Airflow and the warehouse schemas.
- `data/`: Seed CSV files mapped automatically into the Airflow container.

## Architecture Notes
Additional architecture documentation to be added here.


## Contributing
Contributions are welcome! Please open an issue first.
