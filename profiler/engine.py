from profiler.stats import get_column_stats


def profile_table(adapter, table, sample_percent):
    print(f"\nProfiling table: {table}")

    schema = adapter.get_schema(table)

    if not schema:
        print(f"No schema found for table: {table}")
        return {
            "table_name": table,
            "row_count": 0,
            "columns": []
        }

    columns = [col[0] for col in schema]

    table_result = {
        "table_name": table,
        "row_count": adapter.get_row_count(table),
        "columns": []
    }

    for column in columns:
        print(f"    Profiling {table}.{column}")
        stats = get_column_stats(adapter.conn, table, column)
        table_result["columns"].append(stats)

    return table_result


def run_profiling(adapter, tables, sample_percent, workers):
    results = []

    for table in tables:
        result = profile_table(adapter, table, sample_percent)
        results.append(result)

    return results