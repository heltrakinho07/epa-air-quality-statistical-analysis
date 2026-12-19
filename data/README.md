# Input data / Dados de entrada

The Coursera teaching files are not redistributed in this repository. Download your authorized copies from the lab's **Lab Files** menu and place them here with these exact names:

- `c4_epa_air_quality.csv` — original sample, 260 rows and 10 columns including the unnamed index.
- `modified_c4_epa_air_quality.csv` — matched transformed sample, 260 rows and 8 columns.

The original contains the CO-specific AQI and reported arithmetic mean (ppm); the modified file contains `aqi_log`. Seven metadata columns align row by row. The analysis verifies that `aqi_log = log(1 + aqi)` and records the SHA-256 hashes in the results. The data cover only 2018-01-01.

Os ficheiros pedagógicos do Coursera não são redistribuídos. Descarrega as cópias autorizadas no menu **Lab Files** e coloca-as nesta pasta com os nomes anteriores. Não substituas as amostras por dados EPA diferentes sem adaptar e validar o método.

Official sources: [EPA AirData](https://www.epa.gov/outdoor-air-quality-data) · [AirNow AQI basics](https://www.airnow.gov/aqi/aqi-basics/)
