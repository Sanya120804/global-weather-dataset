# GLOBAL WEATHER DATASET
## Exploratory Data Analysis (EDA) Report

**Project Title:** Global Weather Dataset – Exploratory Data Analysis  
**Project Type:** Data Science  
**Tools Used:** Python, Pandas, NumPy, Matplotlib  
**Dataset:** Global Weather Repository  
**Records Analysed:** 170,927  
**Countries:** 191  
**Locations:** 267  

---

## 1. Introduction

Weather data provides valuable information about atmospheric conditions across different geographical regions. Analysing weather patterns helps identify variations in temperature, humidity, precipitation, wind speed, atmospheric pressure and other meteorological variables.

This project performs Exploratory Data Analysis (EDA) on the Global Weather Repository dataset to identify patterns, relationships, distributions and differences in weather conditions across countries and locations.

Python libraries were used to clean, organise, analyse and visualise the dataset.

## 2. Objectives

The main objectives of this project are:

- Understand the structure and characteristics of the dataset.
- Perform descriptive statistical analysis.
- Examine temperature, humidity, wind speed and precipitation distributions.
- Identify correlations between weather variables.
- Compare average weather conditions across countries.
- Analyse monthly variations in weather parameters.
- Identify the warmest and coldest locations.
- Present findings through graphical visualisations.

## 3. Dataset Description

The Global Weather Repository dataset contains weather observations collected across multiple geographical locations.

The analytical dataset contains:

| Parameter | Value |
|---|---:|
| Total records | 170,927 |
| Countries | 191 |
| Locations | 267 |
| Analytical columns | 35 |
| Date range | 16 May 2024 – 13 October 2026 |

The dataset includes variables such as:

- Temperature (°C and °F)
- Feels-like temperature
- Humidity
- Wind speed and direction
- Atmospheric pressure
- Precipitation
- Cloud cover
- Visibility
- UV index
- Air quality measurements
- Sunrise and sunset
- Moonrise, moonset and moon phase
- Geographic coordinates and time zones

## 4. Tools and Technologies

The following technologies were used:

**Python:** Main programming language for data analysis.

**Pandas:** Data loading, cleaning, manipulation and statistical analysis.

**NumPy:** Numerical operations.

**Matplotlib:** Data visualisation, including histograms, box plots, scatter plots, bar charts and correlation heatmaps.

**Visual Studio Code:** Development environment.

## 5. Data Cleaning and Preprocessing

Before performing EDA, the original dataset was examined and cleaned.

The original dataset contained 170,928 records and 41 columns.

The following preprocessing operations were performed:

1. Duplicate records were identified and one duplicate country-location-timestamp record was removed.
2. Country names were standardised to maintain consistency.
3. Location names were examined for inconsistencies.
4. Date and time values were converted into appropriate datetime formats.
5. Time-zone labels were standardised.
6. Missing values and invalid measurements were examined.
7. Quality flags were created for suspicious weather measurements and location anomalies.
8. An analytical dataset containing 35 selected columns was exported.

The final analytical dataset contained **170,927 records and 35 columns**.

Suspicious measurements were flagged for review rather than automatically deleted, preserving the original observations for further investigation.

## 6. Descriptive Statistical Analysis

Descriptive statistics were calculated to understand the distribution and central tendency of numerical variables.

### Overall Weather Statistics

| Weather parameter | Mean | Minimum | Maximum |
|---|---:|---:|---:|
| Temperature | 21.45°C | -29.80°C | 79.30°C |
| Humidity | 67.06% | 2% | 100% |
| Wind speed | 12.67 km/h | — | 2963.20 km/h |
| Precipitation | 0.13 mm | — | 74.52 mm |
| UV index | 3.05 | — | 16.30 |
| Visibility | 9.50 km | 0 km | 32 km |

The results indicate considerable variation in weather conditions across the dataset.

Some maximum values, particularly temperature and wind speed, are unusual and were retained with quality flags for further review.

### Distribution Analysis

Histograms were generated for:

- Temperature
- Humidity
- Wind speed

Box plots were also created to examine the spread of values and identify potential outliers.

These visualisations help understand the distribution of individual weather parameters and identify observations that require further investigation.

## 7. Correlation Analysis

A correlation matrix was generated to examine relationships between selected numerical weather variables.

The following relationships were observed:

| Variables | Correlation |
|---|---:|
| Temperature and feels-like temperature | +0.98 |
| Humidity and cloud cover | +0.50 |
| Temperature and UV index | +0.48 |
| Humidity and UV index | -0.53 |
| Temperature and humidity | -0.34 |
| Temperature and atmospheric pressure | -0.30 |

### Interpretation

- Temperature and feels-like temperature show a very strong positive correlation.
- Humidity and cloud cover show a moderate positive relationship.
- Temperature and UV index show a moderate positive relationship.
- Humidity and UV index show a moderate negative relationship.

A correlation does not establish causation. These results represent pooled observations from different geographical regions and should be interpreted with geographical and seasonal differences in mind.

## 8. Country-Wise Temperature Analysis

Average temperatures were calculated for each country.

### Ten Warmest Countries

| Country | Average temperature |
|---|---:|
| Qatar | 32.97°C |
| United Arab Emirates | 32.53°C |
| Cambodia | 32.09°C |
| Oman | 31.80°C |
| Kuwait | 31.64°C |
| Djibouti | 31.49°C |
| Bangladesh | 31.30°C |
| Saudi Arabia | 31.13°C |
| Thailand | 31.09°C |
| India | 30.68°C |

### Ten Coldest Countries

| Country | Average temperature |
|---|---:|
| Iceland | 5.72°C |
| Mongolia | 6.06°C |
| Canada | 6.62°C |
| Norway | 8.36°C |
| Andorra | 9.02°C |
| United States of America | 9.44°C |
| Finland | 9.48°C |
| Estonia | 9.82°C |
| Lithuania | 10.09°C |
| Russia | 9.60°C |

*Note: The rankings are based on the computed dataset averages and are not definitive national climate rankings.*

## 9. Monthly Weather Trend Analysis

Monthly averages were calculated for selected weather parameters using the observation timestamp.

### Monthly Average Temperature

| Month | Temperature |
|---|---:|
| January | 16.07°C |
| February | 16.71°C |
| March | 18.70°C |
| April | 20.71°C |
| May | 22.96°C |
| June | 24.79°C |
| July | 25.05°C |
| August | 24.79°C |
| September | 23.40°C |
| October | 21.41°C |
| November | 18.89°C |
| December | 17.00°C |

The highest pooled monthly average temperature was observed in July at 25.05°C.

### Monthly Average Humidity

Humidity ranged from 63.77% in June to 70.59% in December.

### Other Monthly Trends

Monthly analysis was also performed for:

- Wind speed
- Precipitation
- UV index
- Cloud cover
- Atmospheric pressure
- Visibility

The results were visualised using line graphs to identify changes across the twelve calendar months.

**Important limitation:** These are global monthly averages combining observations from both hemispheres and multiple countries. They should not be interpreted as the seasonal pattern of an individual country.

## 10. Scatter Plot Analysis

Scatter plots were generated to examine relationships between selected variables:

1. Temperature vs humidity
2. Temperature vs wind speed
3. Humidity vs precipitation
4. UV index vs temperature

These plots provide a visual representation of relationships, clusters and potential outliers within the dataset.

## 11. Additional Country-Wise Comparisons

Country-level averages were also calculated for:

- Humidity
- Wind speed
- UV index
- Precipitation
- Cloud cover
- Atmospheric pressure
- Visibility

Bar charts were generated to display the ten countries with the highest average values for each parameter.

These comparisons help identify geographical differences in the observed weather conditions.

## 12. Location-Based Temperature Analysis

To improve the reliability of location comparisons, locations containing at least 800 records were selected.

This produced 183 locations for further comparison.

### Warmest Locations

The highest average temperatures were observed in:

- Qatar – 32.97°C
- United Arab Emirates – 32.53°C
- Cambodia – 32.10°C
- Thailand – 31.95°C
- Oman – 31.80°C

### Coldest Locations

The lowest average temperatures were observed in:

- Mongolia – 6.06°C
- Canada – 6.62°C
- Norway – 8.43°C
- Andorra – 9.02°C
- United States – 9.32°C

A country comparison using these selected locations was also generated.

## 13. Key Findings

The major findings of the analysis are:

1. The dataset contains 170,927 weather observations from 191 countries.
2. The overall average temperature was 21.45°C.
3. The overall average humidity was 67.06%.
4. Qatar recorded the highest country-level average temperature in the analysis.
5. Iceland recorded the lowest country-level average temperature.
6. Temperature and feels-like temperature demonstrated a strong positive correlation.
7. Humidity and cloud cover showed a moderate positive relationship.
8. Monthly temperature averages reached their highest value in July.
9. Several unusual measurements were identified and retained with quality flags.
10. Location-based comparisons provided an additional geographical perspective on temperature variation.

## 14. Limitations

The project has several limitations:

- The dataset contains observations from different countries and geographical locations, which may not have identical sampling patterns.
- The data represents periodic weather snapshots rather than a complete hourly historical record.
- Some countries have substantially fewer observations than others.
- Global monthly averages combine both hemispheres and different climate zones.
- Certain extreme values may represent measurement errors or data quality issues.
- Correlation analysis identifies statistical associations but does not establish causation.

These limitations should be considered when interpreting the results.

## 15. Conclusion

This project successfully performed Exploratory Data Analysis on the Global Weather Repository dataset using Python.

The analysis included data cleaning, preprocessing, descriptive statistics, correlation analysis, monthly trend analysis, country-wise comparisons and location-based temperature analysis.

The visualisations helped identify patterns, relationships and unusual observations across multiple weather parameters.

The project demonstrates the application of Python-based data analysis techniques to a large, geographically diverse dataset.

The cleaned analytical dataset and generated visualisations provide a foundation for further analysis, including weather prediction, time-series modelling and machine learning applications.

---

**Project Status:** Exploratory Data Analysis Completed  
**Final Dataset:** GlobalWeather_Analytical.csv  
**Analysis Script:** Data_scientist.py  
**Visualisation Folder:** Graphs/