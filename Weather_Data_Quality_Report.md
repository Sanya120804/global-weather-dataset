# GLOBAL WEATHER DATASET
## Data Cleaning and Quality Report

### 1. Dataset Overview

The Global Weather Repository dataset was used for this project.

| Parameter | Details |
|---|---:|
| Original records | 170,928 |
| Final records | 170,927 |
| Original columns | 41 |
| Final audit columns | 62 |
| Countries | 191 |
| Unique locations | 267 |
| Country-location pairs | 276 |

The dataset covers observations from 16 May 2024 to 13 October 2026.

### 2. Duplicate Removal

Duplicate records were examined using the country, location name and timestamp combination.

- One duplicate record was identified and removed.
- Final exact duplicate rows: 0.
- Final duplicate country-location-timestamp combinations: 0.

### 3. Country and Location Standardisation

Country labels were standardised to improve consistency.

Several inconsistent geographical labels were reviewed using available location information and coordinates.

The following six location anomalies were flagged for manual review:

- Turkey – `-Kingdom`
- Poland – `Moldova`
- Poland – `Beirut`
- Colombia – `Costa Rica`
- Malaysia – `Ivory Ivory Ban`
- Belgium – `Bern`

These values were flagged rather than automatically corrected.

### 4. Time and Time-Zone Standardisation

- The `last_updated` column was converted to datetime format.
- Standardised time-zone labels were created.
- Inconsistent time-zone labels were reviewed and corrected where supported.
- No missing standardised time-zone values remained.
- No location retained multiple standardised time-zone labels.

### 5. Missing Values

The final audit dataset contained 276 missing values in `time_gap_hours`.

These were expected because the first observation for each of the 276 country-location groups has no previous observation from which to calculate a time gap.

No other missing values remained in the final audit dataset.

### 6. Data Validation and Quality Checks

The following variables were examined:

- Temperature
- Feels-like temperature
- Atmospheric pressure
- Wind speed
- Wind gust
- Precipitation
- Humidity
- Cloud cover
- Visibility
- UV index
- Wind direction
- Geographic coordinates

Measurements outside selected review thresholds were flagged for investigation.

### 7. Quality Flags

| Quality flag | Flagged records |
|---|---:|
| Temperature quality | 1 |
| Pressure quality | 2 |
| Wind review | 4 |
| Wind invalid | 1 |
| Extreme UV | 4,880 |
| Coordinate review | 879 |
| Gust review | 4 |
| Gust invalid | 1 |
| Location review | 6 |

These counts overlap because a record can trigger multiple quality flags.

A total of 5,772 records were marked as requiring review. The remaining 165,155 records had no review flags.

### 8. Important Observations

**Temperature:** The maximum recorded temperature was 79.3°C. This was flagged for review rather than deleted.

**Atmospheric pressure:** Two unusually high pressure observations were identified.

**Wind speed:** Extremely high wind speed and gust measurements were flagged for review.

**UV index:** Values above 11 were flagged as extreme. These were not automatically classified as invalid.

**Coordinates:** Geographic inconsistencies were identified, including observations associated with Niamey and one Moroni coordinate outlier.

**Precipitation:** No negative or missing precipitation values were identified.

**Humidity:** Values ranged from 2% to 100%.

**Cloud cover:** Values ranged from 0% to 100%.

### 9. Exported Files

Two processed datasets were exported:

**GlobalWeather_Audit.csv**

Contains the cleaned dataset, validation results and quality flags.

**GlobalWeather_Analytical.csv**

Contains 170,927 records and 35 selected analytical columns for exploratory data analysis.

### 10. Limitations

- Some unusual observations may represent measurement or source-data errors.
- Six location anomalies remain flagged for manual verification.
- Some geographical coordinates require further investigation.
- The dataset contains periodic snapshots rather than a complete hourly historical record.
- Quality flags identify observations for review; they do not independently establish that a measurement is incorrect.

### 11. Conclusion

The dataset underwent duplicate removal, geographical standardisation, datetime conversion, time-zone standardisation and data validation.

Quality flags were retained to preserve potentially useful observations while identifying values requiring further investigation.

The resulting analytical dataset was prepared for descriptive statistics, correlation analysis, geographical comparisons and monthly weather trend analysis.

**Final audit dataset:** 170,927 records × 62 columns  
**Final analytical dataset:** 170,927 records × 35 columns