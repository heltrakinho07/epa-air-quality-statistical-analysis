"""Optional GeoPandas join; provide your own validated US jurisdiction boundaries."""
import argparse
from pathlib import Path
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

def build_map(boundaries, name_field, output):
    root = Path(__file__).resolve().parents[1]
    geo = gpd.read_file(boundaries)
    data = pd.read_csv(root/"results/jurisdiction_summary.csv")
    data.loc[data.low_sample_n_lt_5,"mean_aqi"] = float("nan")
    def normalize(values):
        return values.astype(str).str.strip().str.casefold()
    geo["_join"] = normalize(geo[name_field])
    data["_join"] = normalize(data["state_name"])
    if not geo["_join"].isin(data["_join"]).any():
        raise ValueError("No names match: inspect boundary schema and name conventions")
    result = geo.merge(data, on="_join", how="left",validate="many_to_one")
    ax = result.plot(column="mean_aqi", cmap="viridis", legend=True,
                     missing_kwds={"color":"lightgrey","label":"Unmatched or n < 5"},
                     figsize=(11,7))
    ax.set_title("Mean CO-specific AQI | 1 Jan 2018 | sample groups n ≥ 5")
    ax.set_axis_off()
    plt.savefig(output,bbox_inches="tight")

if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("boundaries")
    p.add_argument("--name-field",required=True)
    p.add_argument("--output",default="jurisdiction_map.png")
    args=p.parse_args()
    build_map(args.boundaries,args.name_field,args.output)
