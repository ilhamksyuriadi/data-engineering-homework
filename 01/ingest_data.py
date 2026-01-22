import pandas as pd
from sqlalchemy import create_engine

print("Connecting to database...")
# Connect to PostgreSQL
engine = create_engine('postgresql://postgres:postgres@localhost:5433/ny_taxi')

print("Loading green taxi data from parquet file...")
# Load green taxi trips data
df_green = pd.read_parquet('green_tripdata_2025-11.parquet')
print(f"Loaded {len(df_green)} rows")

print("Inserting green taxi data into database...")
# Insert into database
df_green.to_sql('green_taxi_trips', engine, if_exists='replace', index=False, chunksize=10000)
print("Green taxi data inserted successfully!")

print("Loading taxi zones data from CSV...")
# Load taxi zones
df_zones = pd.read_csv('taxi_zone_lookup.csv')
print(f"Loaded {len(df_zones)} zones")

print("Inserting taxi zones into database...")
# Insert into database
df_zones.to_sql('taxi_zones', engine, if_exists='replace', index=False)
print("Taxi zones inserted successfully!")

print("\nAll data loaded! You can now run SQL queries.")