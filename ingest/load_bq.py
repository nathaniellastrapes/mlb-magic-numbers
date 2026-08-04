from google.cloud import bigquery
import logging
from extract_api import get_standings

logger = logging.getLogger(__name__)

def load_standings_to_bq(rows, project_id, dataset_id, table_id):
    client = bigquery.Client(project=project_id)

    table_ref = f"{project_id}.{dataset_id}.{table_id}"

    schema = [
        bigquery.SchemaField("league_id", "INTEGER", mode="NULLABLE"),
        bigquery.SchemaField("division_id", "INTEGER", mode="NULLABLE"),
        bigquery.SchemaField("team_id", "INTEGER", mode="NULLABLE"),
        bigquery.SchemaField("team_name", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("wins", "INTEGER", mode="NULLABLE"),
        bigquery.SchemaField("losses", "INTEGER", mode="NULLABLE"),
        bigquery.SchemaField("league_rank", "STRING", mode="NULLABLE"),
        bigquery.SchemaField("division_rank", "STRING", mode="NULLABLE"),
    ]

    job_config = bigquery.LoadJobConfig(
        schema=schema,
        write_disposition="WRITE_TRUNCATE",  
    )

    load_job = client.load_table_from_json(rows, table_ref, job_config=job_config)
    load_job.result()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # import get_standings from your extract module — what's the correct import line
    # given your actual filename and folder structure?
    
    rows = get_standings("2026")
    load_standings_to_bq(rows, "mlb-magic-numbers", "raw", "standings")