# Executive summary — CO-specific AQI

**Purpose.** Characterize the distribution, data quality and sample variation of 260 educational CO readings on 1 January 2018.

**Findings.** The mean is 6.76, median 5, mode 2 and sample standard deviation 7.06. The central half lies between Q1=2 and Q3=9. All recorded values fall between 0 and 50; these values are within AirNow's 0–50 (“Good”) AQI category, but pertain only to CO in this sample, not the overall air quality of the United States. California represents 66 of 260 readings. Phoenix records the highest observed value (50).

**Quality and sensitivity.** Three site names are missing, no AQI values are missing, and full duplicate rows were not detected. The 1.5×IQR screen flags 14 readings (5.38%) above AQI 19.5. Retaining all readings yields the primary mean of 6.76; excluding flags for sensitivity yields 5.50. AQI log1p transformation reduces adjusted skewness from 2.69 to 0.53. Pearson r=0.960 between reported mean concentration and AQI is a descriptive association, not evidence of causality.

**Recommendation.** Retain flagged readings unless independent quality checks establish errors; investigate station metadata and validate unusual observations. Obtain a broader, multi-date, multi-pollutant sample and assess representativeness before making geographic or temporal conclusions. Use observation counts in jurisdiction comparisons.

**Source:** [EPA AirData](https://www.epa.gov/outdoor-air-quality-data) · [AirNow AQI Basics](https://www.airnow.gov/aqi/aqi-basics/) · Coursera teaching sample.
