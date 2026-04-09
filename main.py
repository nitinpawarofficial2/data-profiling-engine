import json
from adapters.duckdb_adapter import DuckDBAdapter
from profiler.engine import run_profiling

# Configuration
DB_PATH = "tpcds.db"
SAMPLE_PERCENT = 10
WORKERS = 4


def main():
    print("Starting data profiling...")

    adapter = DuckDBAdapter(DB_PATH)

    tables = adapter.get_tables()
    #tables = tables[:5]  # use this for testing

    print(f"Total tables found: {len(tables)}")

    try:
        results = run_profiling(adapter, tables, SAMPLE_PERCENT, WORKERS)

        with open("output/result.json", "w") as f:
            json.dump(results, f, indent=2, default=str)

        print("\nProfiling completed successfully.")
        print("Output saved at: output/result.json")

    except Exception as e:
        print("Error during profiling:", str(e))


if __name__ == "__main__":
    main()