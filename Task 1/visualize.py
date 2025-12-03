# visualize.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")
df = pd.read_csv("weather_forecast.csv", parse_dates=["dt"])

# Line plot: temp over time per city
plt.figure(figsize=(12,6))
for city, group in df.groupby("city"):
    plt.plot(group["dt"], group["temp"], marker='o', label=city)
plt.xlabel("Datetime")
plt.ylabel("Temperature (°C)")
plt.title("Temperature Forecast Over Time")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("temp_over_time.png", dpi=150)
plt.close()

# Humidity distribution per city (boxplot)
plt.figure(figsize=(8,6))
sns.boxplot(data=df, x="city", y="humidity")
plt.title("Humidity Distribution by City")
plt.tight_layout()
plt.savefig("humidity_boxplot.png", dpi=150)
plt.close()

# Day-wise average temperature heatmap
df["date"] = pd.to_datetime(df["dt"]).dt.date
pivot = df.pivot_table(index="city", columns="date", values="temp", aggfunc="mean")
plt.figure(figsize=(10,4))
sns.heatmap(pivot, annot=True, fmt=".1f", linewidths=.5)
plt.title("Average Temperature (°C) — city vs date")
plt.tight_layout()
plt.savefig("temp_heatmap.png", dpi=150)
plt.close()

print("Saved: temp_over_time.png, humidity_boxplot.png, temp_heatmap.png")
