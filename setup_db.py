import duckdb

con = duckdb.connect("tpcds.db")

print("Installing TPC-DS extension...")
con.execute("INSTALL tpcds")
con.execute("LOAD tpcds")

print("Generating data (this may take few minutes)...")

# ~1GB dataset
con.execute("CALL dsdgen(sf=4)")

print("Data generation completed!")

tables = con.execute("SHOW TABLES").fetchall()
print("Tables created:", tables)

con.close()