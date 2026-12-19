# Optional extensions / Extensões opcionais

Install `pip install -r requirements-optional.txt` first.

- `python extensions/interactive_plotly.py` writes a local interactive HTML scatterplot using the aggregate CSV.
- `python extensions/geospatial_map.py path/to/jurisdictions.geojson --name-field NAME --output jurisdiction_map.png` requires independent, validated jurisdiction boundaries and checks name alignment. No boundaries were included; groups with fewer than five readings are masked. Inspect unmatched names and choose a projection appropriate to your boundary data.
- Tableau workflow: [guide](../tableau/README.md).

The Plotly and GeoPandas scripts are optional, syntax-checked but not runtime-tested in the original analysis environment (those libraries were unavailable). A geospatial map is not part of the calculated findings.

PT: Instala as dependências opcionais para gerar os produtos adicionais; os scripts não foram executados por ausência das bibliotecas e, no caso do mapa, de limites geográficos. Não representam resultados validados.
