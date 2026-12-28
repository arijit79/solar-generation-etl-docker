import pandas as pd, streamlit as st
st.title("Solar Plant Generation ETL and Performance Analysis")
df = pd.read_csv("data/solar_generation_etl_docker_cleaned.csv")
st.metric("Total generation kWh", f"{df['generation_kwh'].sum():,.0f}")
st.bar_chart(df.groupby("plant_region")["generation_kwh"].sum())
st.dataframe(df.head(50))
