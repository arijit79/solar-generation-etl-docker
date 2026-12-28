import pandas as pd
df = pd.read_csv("data/solar_generation_etl_docker_cleaned.csv", parse_dates=["date"])
print(df.groupby("plant_region").agg(records=("record_id","count"), total=("generation_kwh","sum"), flag_rate=("underperforming_day","mean")).sort_values("total",ascending=False))
print(df.set_index("date").resample("M")["generation_kwh"].sum())
print("Correlation:", df[["generation_kwh","irradiance_wm2"]].corr().iloc[0,1])
