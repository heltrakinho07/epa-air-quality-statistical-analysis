"""Optional interactive visualization using the aggregate Tableau-ready CSV."""
from pathlib import Path
import pandas as pd
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT/"tableau/jurisdiction_scatter.csv")
fig = px.scatter(data, x="mean_co_ppm", y="mean_aqi", size="observations",
                 hover_name="state_name", hover_data=["median_aqi","observations"],
                 labels={"mean_co_ppm":"Mean CO concentration (ppm)","mean_aqi":"Mean CO-specific AQI"},
                 title="Jurisdiction averages | 1 January 2018 (n ≥ 5)")
fig.update_layout(template="plotly_white")
fig.write_html(ROOT/"visualizations/interactive_jurisdictions.html", include_plotlyjs=True)
