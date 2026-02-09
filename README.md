# Sales Data ETL Pipeline (Python + PostgreSQL)

This project implements a complete ETL (Extract, Transform, Load) pipeline using Python and PostgreSQL.  
The system extracts raw sales records from a CSV file, cleans and transforms the data using Pandas, and loads structured records into a relational PostgreSQL database for analysis.

---

## Architecture
CSV File → Python Extraction → Data Transformation → PostgreSQL Database

---

## Features
- Extracts raw sales data from CSV
- Cleans and validates dataset using Pandas
- Computes derived field: total_amount
- Loads processed records into PostgreSQL
- Validates ingestion using SQL queries

---

## Tech Stack
- Python
- Pandas
- SQL
- PostgreSQL
- psycopg2
- pgAdmin

---

## Project Structure
sales_etl_project/
│── data/sales_raw.csv
│── etl/extract.py
│── etl/transform.py
│── etl/load.py
│── main.py

---

## Learning Outcomes
- Built real-world ETL pipeline
- Integrated Python with relational databases
- Performed data validation using SQL
- Understood data ingestion workflow
