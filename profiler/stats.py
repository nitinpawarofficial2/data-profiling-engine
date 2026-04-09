def get_column_stats(conn, table_name, column_name):
    """
    Fetch basic statistics for a given column:
    - min
    - max
    - distinct count
    - null count
    """

    stats = {
        "column": column_name,
        "min": None,
        "max": None,
        "distinct_count": 0,
        "null_count": 0
    }

    try:
        query = f"""
        SELECT 
            MIN({column_name}) AS min_val,
            MAX({column_name}) AS max_val,
            COUNT(DISTINCT {column_name}) AS distinct_count,
            COUNT(*) - COUNT({column_name}) AS null_count
        FROM {table_name}
        """

        result = conn.execute(query).fetchone()

        if result:
            min_val, max_val, distinct_count, null_count = result

            stats["min"] = str(min_val) if min_val is not None else None
            stats["max"] = str(max_val) if max_val is not None else None
            stats["distinct_count"] = distinct_count if distinct_count is not None else 0
            stats["null_count"] = null_count if null_count is not None else 0

    except Exception as e:
        print(f"Error while processing {table_name}.{column_name}: {e}")

    return stats


def get_table_row_count(conn, table_name):
    """
    Get total number of rows in a table
    """

    try:
        query = f"SELECT COUNT(*) FROM {table_name}"
        result = conn.execute(query).fetchone()
        return result[0] if result else 0

    except Exception as e:
        print(f"Error while fetching row count for {table_name}: {e}")
        return 0