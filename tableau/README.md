# Tableau-ready visualization / Visualização pronta para Tableau

`jurisdiction_scatter.csv` contains aggregate statistics by jurisdiction for groups of at least 5 readings. It excludes individual station metadata.

1. Connect Tableau Public to the CSV.
2. Columns: **mean_co_ppm** (AVG); Rows: **mean_aqi** (AVG).
3. Marks: Circle; Detail: **state_name**; Size: **observations** (SUM).
4. Add tooltip: jurisdiction, observation count, mean and median AQI, mean CO concentration.
5. Use a high-contrast color, readable axis titles and tooltip text. Title the sheet "CO concentration and AQI by jurisdiction | 1 Jan 2018".
6. Save the workbook and publish to your own Tableau Public profile.

PT: Liga o CSV, usa a concentração média em X e o AQI médio em Y; os pontos representam jurisdições, não estações. Usa o tamanho para informar o número de observações e inclui o número na legenda/tooltip. Não interpretes a relação agrupada como correlação ao nível de registo.

**Status:** export and instructions prepared; interactive workbook not published. / Exportação e guia preparados; workbook interactivo ainda não publicado.
