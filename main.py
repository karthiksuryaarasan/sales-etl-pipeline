from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_to_postgres

df = extract_data("data/sales_raw.csv")
df = transform_data(df)

load_to_postgres(df)

print("✅ Data loaded into PostgreSQL successfully")
