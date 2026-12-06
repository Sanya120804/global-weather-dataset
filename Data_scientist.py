
# ============================================================
# GLOBAL WEATHER DATASET - EXPLORATORY DATA ANALYSIS
# ============================================================

# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# 2. SET PROJECT PATHS

PROJECT_FOLDER = Path(__file__).resolve().parent
DATA_FILE = PROJECT_FOLDER / "GlobalWeather_Analytical.csv"
GRAPHS_FOLDER = PROJECT_FOLDER / "Graphs"

GRAPHS_FOLDER.mkdir(exist_ok=True)


# 3. LOAD DATASET

df = pd.read_csv(DATA_FILE)

df["last_updated"] = pd.to_datetime(df["last_updated"])

df["month"] = df["last_updated"].dt.month

print("\nDATASET LOADED SUCCESSFULLY")
print("Shape:", df.shape)
print("Total records:", len(df))
print("Countries:", df["country"].nunique())
print("Locations:", df["location_name"].nunique())


# HELPER FUNCTION TO SAVE GRAPHS

def save_graph(filename):
    plt.tight_layout()
    plt.savefig(GRAPHS_FOLDER / filename, dpi=300, bbox_inches="tight")
    plt.close()


# ============================================================
# 4. DESCRIPTIVE STATISTICS
# ============================================================

print("\nDESCRIPTIVE STATISTICS")

print(df.describe().round(2))

df.describe().to_csv(
    PROJECT_FOLDER / "Descriptive_Statistics.csv"
)

weather_columns = [
    "temperature_celsius",
    "feels_like_celsius",
    "humidity",
    "pressure_mb",
    "wind_kph",
    "gust_kph",
    "precip_mm",
    "uv_index",
    "cloud",
    "visibility_km"
]

weather_summary = df[weather_columns].describe().round(2)

print("\nWEATHER VARIABLES SUMMARY")
print(weather_summary)


# ============================================================
# 5. HISTOGRAMS
# ============================================================

histogram_columns = [
    "temperature_celsius",
    "humidity",
    "wind_kph"
]

for column in histogram_columns:

    plt.figure(figsize=(9, 5))

    plt.hist(df[column].dropna(), bins=30)

    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")

    save_graph(f"Histogram_{column}.png")


# ============================================================
# 6. BOXPLOTS
# ============================================================

boxplot_columns = [
    "temperature_celsius",
    "humidity",
    "wind_kph"
]

for column in boxplot_columns:

    plt.figure(figsize=(8, 5))

    plt.boxplot(df[column].dropna())

    plt.title(f"Box Plot of {column}")
    plt.ylabel(column)

    save_graph(f"Boxplot_{column}.png")


# ============================================================
# 7. CORRELATION MATRIX
# ============================================================

correlation_columns = [
    "temperature_celsius",
    "feels_like_celsius",
    "humidity",
    "pressure_mb",
    "wind_kph",
    "precip_mm",
    "uv_index",
    "cloud",
    "visibility_km"
]

correlation_matrix = df[correlation_columns].corr()

print("\nCORRELATION MATRIX")
print(correlation_matrix.round(2))

correlation_matrix.to_csv(
    PROJECT_FOLDER / "Correlation_Matrix.csv"
)

plt.figure(figsize=(11, 8))

plt.imshow(
    correlation_matrix,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation Coefficient")

plt.xticks(
    range(len(correlation_columns)),
    correlation_columns,
    rotation=45,
    ha="right"
)

plt.yticks(
    range(len(correlation_columns)),
    correlation_columns
)

for i in range(len(correlation_columns)):
    for j in range(len(correlation_columns)):

        plt.text(
            j,
            i,
            f"{correlation_matrix.iloc[i, j]:.2f}",
            ha="center",
            va="center",
            fontsize=8
        )

plt.title("Weather Variables Correlation Matrix")

save_graph("Correlation_Heatmap.png")


# ============================================================
# 8. COUNTRY-WISE TEMPERATURE ANALYSIS
# ============================================================

country_temperature = (
    df.groupby("country")["temperature_celsius"]
    .mean()
    .sort_values(ascending=False)
)

print("\nCOUNTRY-WISE AVERAGE TEMPERATURE")
print(country_temperature.round(2))

top_10_hot = country_temperature.head(10)

top_10_cold = country_temperature.tail(10)


# TOP 10 HOTTEST COUNTRIES

plt.figure(figsize=(11, 6))

top_10_hot.sort_values().plot(kind="barh")

plt.title("Top 10 Hottest Countries")
plt.xlabel("Average Temperature (°C)")
plt.ylabel("Country")

save_graph("Top_10_Hottest_Countries.png")


# TOP 10 COLDEST COUNTRIES

plt.figure(figsize=(11, 6))

top_10_cold.sort_values(ascending=False).plot(kind="barh")

plt.title("Top 10 Coldest Countries")
plt.xlabel("Average Temperature (°C)")
plt.ylabel("Country")

save_graph("Top_10_Coldest_Countries.png")


# ============================================================
# 9. MONTHLY WEATHER TREND ANALYSIS
# ============================================================

monthly_variables = {
    "temperature_celsius": "Temperature",
    "humidity": "Humidity",
    "wind_kph": "Wind Speed",
    "precip_mm": "Precipitation",
    "uv_index": "UV Index",
    "cloud": "Cloud Cover",
    "pressure_mb": "Atmospheric Pressure",
    "visibility_km": "Visibility"
}

monthly_results = {}

for column, title in monthly_variables.items():

    monthly_average = (
        df.groupby("month")[column]
        .mean()
    )

    monthly_results[column] = monthly_average

    print(f"\nMONTHLY AVERAGE {title.upper()}")
    print(monthly_average.round(2))

    plt.figure(figsize=(11, 5))

    plt.plot(
        monthly_average.index,
        monthly_average.values,
        marker="o",
        linestyle="-"
    )

    plt.title(f"Average {title} by Month")
    plt.xlabel("Month")
    plt.ylabel(f"Average {title}")

    plt.xticks(range(1, 13))
    plt.grid(alpha=0.3)

    save_graph(f"Monthly_{title.replace(' ', '_')}.png")


monthly_table = pd.DataFrame(monthly_results)

monthly_table.to_csv(
    PROJECT_FOLDER / "Monthly_Weather_Analysis.csv"
)


# ============================================================
# 10. TEMPERATURE AND HUMIDITY COMPARISON
# ============================================================

monthly_weather = df.groupby("month").agg(
    avg_temperature=("temperature_celsius", "mean"),
    avg_humidity=("humidity", "mean")
)

print("\nMONTHLY TEMPERATURE AND HUMIDITY")
print(monthly_weather.round(2))

plt.figure(figsize=(11, 5))

plt.plot(
    monthly_weather.index,
    monthly_weather["avg_temperature"],
    marker="o",
    label="Average Temperature (°C)"
)

plt.plot(
    monthly_weather.index,
    monthly_weather["avg_humidity"],
    marker="o",
    label="Average Humidity (%)"
)

plt.title("Monthly Temperature and Humidity Trends")
plt.xlabel("Month")
plt.ylabel("Average Value")
plt.xticks(range(1, 13))
plt.legend()
plt.grid(alpha=0.3)

save_graph("Monthly_Temperature_Humidity.png")


# ============================================================
# 11. SCATTER PLOTS
# ============================================================

scatter_plots = [
    ("temperature_celsius", "humidity",
     "Temperature vs Humidity"),

    ("temperature_celsius", "wind_kph",
     "Temperature vs Wind Speed"),

    ("humidity", "precip_mm",
     "Humidity vs Precipitation"),

    ("temperature_celsius", "uv_index",
     "UV Index vs Temperature")
]

for x_column, y_column, title in scatter_plots:

    plt.figure(figsize=(9, 5))

    plt.scatter(
        df[x_column],
        df[y_column],
        alpha=0.3
    )

    plt.title(title)
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.grid(alpha=0.3)

    filename = title.replace(" ", "_") + ".png"

    save_graph(filename)


# ============================================================
# 12. TOP 10 COUNTRY COMPARISONS
# ============================================================

country_variables = {
    "humidity": "Highest Average Humidity",
    "wind_kph": "Highest Average Wind Speed",
    "uv_index": "Highest Average UV Index",
    "precip_mm": "Highest Average Precipitation",
    "cloud": "Highest Average Cloud Cover",
    "pressure_mb": "Highest Average Atmospheric Pressure",
    "visibility_km": "Highest Average Visibility"
}

for column, title in country_variables.items():

    top_10 = (
        df.groupby("country")[column]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    print(f"\n{title.upper()}")
    print(top_10.round(2))

    plt.figure(figsize=(11, 6))

    top_10.sort_values().plot(kind="barh")

    plt.title(f"Top 10 Countries by {title}")
    plt.xlabel(f"Average {column}")
    plt.ylabel("Country")

    filename = "Top_10_" + column + ".png"

    save_graph(filename)


# ============================================================
# 13. LOCATION-WISE TEMPERATURE ANALYSIS
# ============================================================

location_stats = (
    df.groupby(["country", "location_name"])
    .agg(
        records=("temperature_celsius", "count"),
        avg_temperature=("temperature_celsius", "mean")
    )
    .reset_index()
)

reliable_locations = location_stats[
    location_stats["records"] >= 800
]

print("\nRELIABLE LOCATIONS")
print(reliable_locations.shape)


# TOP 10 WARMEST LOCATIONS

top_10_locations_hot = (
    reliable_locations
    .sort_values("avg_temperature", ascending=False)
    .head(10)
)

print("\nTOP 10 WARMEST LOCATIONS")
print(top_10_locations_hot.round(2))

plt.figure(figsize=(11, 6))

plt.barh(
    top_10_locations_hot["location_name"],
    top_10_locations_hot["avg_temperature"]
)

plt.title("Top 10 Warmest Locations")
plt.xlabel("Average Temperature (°C)")
plt.ylabel("Location")
plt.gca().invert_yaxis()

save_graph("Top_10_Warmest_Locations.png")


# TOP 10 COLDEST LOCATIONS

top_10_locations_cold = (
    reliable_locations
    .sort_values("avg_temperature", ascending=True)
    .head(10)
)

print("\nTOP 10 COLDEST LOCATIONS")
print(top_10_locations_cold.round(2))

plt.figure(figsize=(11, 6))

plt.barh(
    top_10_locations_cold["location_name"],
    top_10_locations_cold["avg_temperature"]
)

plt.title("Top 10 Coldest Locations")
plt.xlabel("Average Temperature (°C)")
plt.ylabel("Location")
plt.gca().invert_yaxis()

save_graph("Top_10_Coldest_Locations.png")


# ============================================================
# 14. COUNTRY COMPARISON USING RELIABLE LOCATIONS
# ============================================================

country_comparison = (
    reliable_locations.groupby("country")
    .agg(
        avg_temperature=("avg_temperature", "mean"),
        locations=("location_name", "count")
    )
    .sort_values("avg_temperature", ascending=False)
)

print("\nCOUNTRY TEMPERATURE COMPARISON")
print(country_comparison.round(2))

warmest_countries = country_comparison.head(10)

coldest_countries = country_comparison.tail(10)


plt.figure(figsize=(15, 7))

plt.subplot(1, 2, 1)

warmest_countries.sort_values(
    "avg_temperature"
)["avg_temperature"].plot(kind="barh")

plt.title("Warmest Countries")
plt.xlabel("Average Temperature (°C)")


plt.subplot(1, 2, 2)

coldest_countries.sort_values(
    "avg_temperature",
    ascending=False
)["avg_temperature"].plot(kind="barh")

plt.title("Coldest Countries")
plt.xlabel("Average Temperature (°C)")

save_graph("Warmest_Coldest_Country_Comparison.png")


# ============================================================
# 15. OVERALL DATASET FINDINGS
# ============================================================

print("\n===================================")
print("GLOBAL WEATHER DATASET - EDA SUMMARY")
print("===================================")

print("TOTAL RECORDS:", len(df))
print("COUNTRIES:", df["country"].nunique())
print("LOCATIONS:", df["location_name"].nunique())

print("\nAVERAGE TEMPERATURE:")
print(round(df["temperature_celsius"].mean(), 2), "°C")

print("\nAVERAGE HUMIDITY:")
print(round(df["humidity"].mean(), 2), "%")

print("\nAVERAGE WIND SPEED:")
print(round(df["wind_kph"].mean(), 2), "km/h")

print("\nAVERAGE PRECIPITATION:")
print(round(df["precip_mm"].mean(), 2), "mm")

print("\nAVERAGE UV INDEX:")
print(round(df["uv_index"].mean(), 2))


# ============================================================
# 16. EXPORT FINAL ANALYSIS TABLES
# ============================================================

country_temperature.to_csv(
    PROJECT_FOLDER / "Country_Temperature_Averages.csv"
)

reliable_locations.to_csv(
    PROJECT_FOLDER / "Location_Temperature_Analysis.csv",
    index=False
)

country_comparison.to_csv(
    PROJECT_FOLDER / "Country_Temperature_Comparison.csv"
)


print("\n===================================")
print("EDA ANALYSIS COMPLETED SUCCESSFULLY")
print("===================================")

print("All graphs saved in:", GRAPHS_FOLDER)
print("Analysis tables saved in:", PROJECT_FOLDER)
