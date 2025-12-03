# streamlit_app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Weather Dashboard", layout="wide")
st.title("Weather Forecast Dashboard")

df = pd.read_csv("weather_forecast.csv", parse_dates=["dt"])
cities = df["city"].unique().tolist()
city = st.sidebar.selectbox("Select city", cities)
start = st.sidebar.date_input("Start date", df["dt"].dt.date.min())
end = st.sidebar.date_input("End date", df["dt"].dt.date.max())

mask = (df["city"] == city) & (df["dt"].dt.date >= start) & (df["dt"].dt.date <= end)
filtered = df.loc[mask].copy()

st.header(f"City: {city}")
st.write(f"Showing {len(filtered)} records from {start} to {end}")

# Line chart using matplotlib
fig, ax = plt.subplots(figsize=(10,4))
sns.lineplot(data=filtered, x="dt", y="temp", marker="o", ax=ax)
ax.set_xlabel("Datetime")
ax.set_ylabel("Temperature (°C)")
ax.set_title("Temperature over time")
plt.xticks(rotation=45)
st.pyplot(fig)

# other metrics
col1, col2, col3 = st.columns(3)
if not filtered.empty:
    col1.metric("Avg Temp (°C)", f"{filtered['temp'].mean():.1f}")
    col2.metric("Avg Humidity (%)", f"{filtered['humidity'].mean():.0f}")
    col3.metric("Avg Wind Speed (m/s)", f"{filtered['wind_speed'].mean():.1f}")
else:
    col1.write("No data")
    col2.write("")
    col3.write("")

# Show raw table
with st.expander("Show raw data (first 50 rows)"):
    st.dataframe(filtered.head(50))
