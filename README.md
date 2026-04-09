# Data Profiling Project

## Overview
This project is a simple data profiling tool built using Python and DuckDB.  
It reads tables from a TPC-DS dataset (~1 GB) and generates basic column-level statistics.

## What it does
- Reads all tables from DuckDB
- Calculates:
  - Minimum value
  - Maximum value
  - Distinct count
  - Null count
- Stores the result in a JSON file

## Project Structure
- adapters/ → Database connection and queries  
- profiler/ → Profiling logic  
- output/ → Final result file  
- main.py → Entry point  
- setup_db.py → Script to generate sample data  

## How to run

### Step 1: Install dependency
	pip install duckdb


### Step 2: Generate data
	python setup_db.py


### Step 3: Run profiling
	python main.py

## Output
The result will be saved in:output/result.json