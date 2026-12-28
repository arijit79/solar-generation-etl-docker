import os, pandas as pd
from sqlalchemy import create_engine
df = pd.read_csv("data/solar_generation_etl_docker_cleaned.csv", parse_dates=["date"])
df["generation_per_irradiance"] = df["generation_kwh"] / df["irradiance_wm2"]
engine = create_engine(os.environ["DATABASE_URL"])
df.to_sql("solar_generation", engine, if_exists="replace", index=False)
print(f"Loaded {len(df)} rows")
