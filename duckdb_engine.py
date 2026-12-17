
import duckdb

def get_csv_info(csv_path):
    con = duckdb.connect()

    result = con.execute(
        f"DESCRIBE SELECT * FROM read_csv_auto('{csv_path}')"
    ).fetchall()

    con.close()
    return result




def run_query(csv_path, query):
    con = duckdb.connect()

    # Safely escape single quotes in the file path
    safe_path = str(csv_path).replace("'", "''")

    con.execute(f"""
        CREATE VIEW uploaded_data AS
        SELECT * FROM read_csv_auto('{safe_path}')
    """)

    result = con.execute(query).fetchall()
    columns = [col[0] for col in con.description]

    con.close()

    return {
        "columns": columns,
        "rows": result
    }
