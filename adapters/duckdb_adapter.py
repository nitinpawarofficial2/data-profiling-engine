import duckdb


class DuckDBAdapter:
    def __init__(self, db_path):
        self.conn = duckdb.connect(db_path)

    def get_tables(self):
        result = self.conn.execute("SHOW TABLES").fetchall()
        return [row[0] for row in result]

    def get_schema(self, table):
        result = self.conn.execute(f"PRAGMA table_info('{table}')").fetchall()
        return [(row[1], row[2]) for row in result]

    def get_row_count(self, table):
        return self.conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]

    def run_query(self, query):
        return self.conn.execute(query).fetchall()