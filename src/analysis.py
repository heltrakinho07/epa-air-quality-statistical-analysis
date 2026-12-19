"""Reproducible descriptive analysis of the two educational EPA CO datasets."""
from pathlib import Path
import argparse
import json
import hashlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy.stats import skew, pearsonr, spearmanr

META = ["date_local","state_name","county_name","city_name","local_site_name",
        "parameter_name","units_of_measure"]

def load_inputs(raw_path, log_path):
    raw = pd.read_csv(raw_path)
    transformed = pd.read_csv(log_path)
    raw = raw.drop(columns=["Unnamed: 0"], errors="ignore")
    required = set(META + ["arithmetic_mean","aqi"])
    if not required.issubset(raw.columns) or not set(META+["aqi_log"]).issubset(transformed.columns):
        raise ValueError("Unexpected input schema")
    if len(raw) != len(transformed) or not raw[META].equals(transformed[META]):
        raise ValueError("Metadata alignment check failed")
    raw["date_local"] = pd.to_datetime(raw["date_local"], errors="raise")
    if raw["aqi"].isna().any() or not raw["aqi"].between(0,500).all():
        raise ValueError("AQI must be present and between 0 and 500")
    if raw["arithmetic_mean"].isna().any() or not raw["arithmetic_mean"].ge(0).all():
        raise ValueError("Invalid concentration")
    error = np.abs(np.log1p(raw["aqi"]) - transformed["aqi_log"])
    if not np.allclose(error, 0, atol=1e-9, rtol=0):
        raise ValueError("Expected log1p(AQI) values")
    raw["aqi_log"] = transformed["aqi_log"].to_numpy()
    return raw, float(error.max())

def describe(series):
    return {"count":int(series.count()),"mean":float(series.mean()),"median":float(series.median()),
            "mode":[float(v) for v in series.mode()],"std_sample":float(series.std(ddof=1)),
            "variance_sample":float(series.var(ddof=1)), "min":float(series.min()),
            "q1":float(series.quantile(.25)), "q3":float(series.quantile(.75)),
            "max":float(series.max()), "iqr":float(series.quantile(.75)-series.quantile(.25)),
            "range":float(series.max()-series.min()), "skewness_adjusted":float(skew(series,bias=False))}

def summarize(d, log_error):
    a = describe(d.aqi); l = describe(d.aqi_log); c = describe(d.arithmetic_mean)
    lower,upper = a["q1"]-1.5*a["iqr"],a["q3"]+1.5*a["iqr"]
    flagged = ~d.aqi.between(lower,upper)
    date_values = sorted(d.date_local.dt.strftime("%Y-%m-%d").unique().tolist())
    stats = {
        "observations":len(d), "jurisdictions":int(d.state_name.nunique()),
        "dates":date_values, "missing_site_names":int(d.local_site_name.isna().sum()),
        "duplicate_rows_excluding_index":int(d.duplicated().sum()),
        "aqi":a,"log1p_aqi":l,"arithmetic_mean_ppm":c,
        "log1p_max_abs_error":log_error,
        "iqr_screen":{"lower":lower,"upper":upper,"flagged":int(flagged.sum()),
                      "flagged_pct":float(100*flagged.mean()),"retained":int((~flagged).sum()),
                      "mean_without_flagged":float(d.loc[~flagged,"aqi"].mean())},
        "aqi_0_50":int(d.aqi.between(0,50).sum()),"aqi_above_100":int(d.aqi.gt(100).sum()),
        "pearson_aqi_concentration":float(pearsonr(d.aqi,d.arithmetic_mean).statistic),
        "spearman_aqi_concentration":float(spearmanr(d.aqi,d.arithmetic_mean).statistic),
        "max_aqi_location":{"jurisdiction":str(d.loc[d.aqi.idxmax(),"state_name"]),
                            "county":str(d.loc[d.aqi.idxmax(),"county_name"]),
                            "city":str(d.loc[d.aqi.idxmax(),"city_name"])},
        "largest_sample_jurisdiction":str(d.state_name.value_counts().idxmax()),
        "largest_sample_count":int(d.state_name.value_counts().max())
    }
    states = d.groupby("state_name",as_index=False).agg(observations=("aqi","size"),
        mean_aqi=("aqi","mean"), median_aqi=("aqi","median"), min_aqi=("aqi","min"),
        max_aqi=("aqi","max"), std_aqi=("aqi","std"),mean_co_ppm=("arithmetic_mean","mean"))
    states["low_sample_n_lt_5"] = states.observations < 5
    return stats,states.sort_values(["observations","state_name"],ascending=[False,True]),flagged

def make_plots(d, stats, states, out):
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update({"svg.fonttype":"none","axes.spines.top":False,"axes.spines.right":False,
                         "font.family":"DejaVu Sans","figure.facecolor":"white"})
    navy,teal,orange = "#174867","#168678","#B65E25"
    def save(fig,name):
        fig.tight_layout()
        fig.savefig(out/name,format="svg",bbox_inches="tight",metadata={"Date":None})
        plt.close(fig)
    fig,ax=plt.subplots(1,2,figsize=(10.5,4.2))
    sns.histplot(d.aqi,bins=np.arange(-.5,51.5,2),ax=ax[0],color=navy,edgecolor="white")
    ax[0].axvline(stats["aqi"]["median"],label="Median",color=orange,linestyle="--",linewidth=2)
    ax[0].set(title=f"Original AQI | skewness {stats['aqi']['skewness_adjusted']:.2f}",xlabel="CO-specific AQI",ylabel="Observations");ax[0].legend()
    sns.histplot(d.aqi_log,bins=16,ax=ax[1],color=teal,edgecolor="white")
    ax[1].set(title=f"log(1 + AQI) | skewness {stats['log1p_aqi']['skewness_adjusted']:.2f}",xlabel="Transformed AQI (not original units)",ylabel="Observations")
    fig.suptitle("Distribution before and after transformation",fontweight="bold")
    save(fig,"distribution.svg")
    fig,ax=plt.subplots(figsize=(8,3.1))
    sns.boxplot(x=d.aqi,ax=ax,color="#92C9D6",flierprops={"marker":"o","markerfacecolor":orange,"markeredgecolor":"#704018","markersize":5})
    ax.axvline(stats["iqr_screen"]["upper"],color=orange,linestyle="--",label="Upper IQR fence")
    ax.set(xlabel="CO-specific AQI",title="Statistical outliers are review flags, not automatic errors")
    ax.legend();save(fig,"outlier_review.svg")
    top=states.head(12).sort_values("observations")
    fig,ax=plt.subplots(figsize=(8,5.5))
    ax.barh(top.state_name,top.observations,color=navy)
    ax.bar_label(ax.containers[0],padding=4)
    ax.set(xlabel="Observations",title="Uneven sample coverage | 12 most represented jurisdictions",xlim=(0,top.observations.max()*1.2))
    save(fig,"sample_coverage.svg")
    eligible=states[~states.low_sample_n_lt_5].sort_values("mean_aqi")
    fig,ax=plt.subplots(figsize=(8,5.5))
    ax.barh(eligible.state_name,eligible.mean_aqi,color=teal)
    for i,(_,r) in enumerate(eligible.iterrows()):
        ax.text(r.mean_aqi+.17,i,f"{r.mean_aqi:.1f} (n={int(r.observations)})",va="center",fontsize=9)
    ax.set(xlabel="Mean CO-specific AQI",title="Sample means | jurisdictions with at least 5 observations",xlim=(0,eligible.mean_aqi.max()*1.3))
    save(fig,"jurisdiction_comparison.svg")
    fig,ax=plt.subplots(figsize=(7.5,4.6))
    ax.scatter(d.arithmetic_mean,d.aqi,s=24,alpha=.48,color=navy,edgecolors="none")
    ax.set(xlabel="Recorded arithmetic mean (ppm)",ylabel="CO-specific AQI",title=f"Concentration and AQI | Pearson r = {stats['pearson_aqi_concentration']:.3f}")
    save(fig,"concentration_scatter.svg")
    fig,ax=plt.subplots(figsize=(7,3.6))
    bars=ax.bar(["All observations","Without IQR flags"],[stats["aqi"]["mean"],stats["iqr_screen"]["mean_without_flagged"]],color=[navy,teal])
    ax.bar_label(bars,fmt="%.2f",padding=4)
    ax.set(ylabel="Mean AQI",title="Sensitivity of the mean to unusually high observations",ylim=(0,stats["aqi"]["mean"]*1.22))
    save(fig,"sensitivity.svg")

def run(raw, log, root):
    root=Path(root); (root/"results").mkdir(parents=True,exist_ok=True); (root/"visualizations").mkdir(exist_ok=True); (root/"tableau").mkdir(exist_ok=True)
    d,error=load_inputs(raw,log)
    s,states,flagged=summarize(d,error)
    s["input_sha256"]={"raw":hashlib.sha256(Path(raw).read_bytes()).hexdigest(),"transformed":hashlib.sha256(Path(log).read_bytes()).hexdigest()}
    (root/"results/summary.json").write_text(json.dumps(s,indent=2)+"\n")
    pd.DataFrame({k:s[k] for k in ["aqi","log1p_aqi","arithmetic_mean_ppm"]}).to_csv(root/"results/descriptive_statistics.csv",index_label="statistic")
    states.to_csv(root/"results/jurisdiction_summary.csv",index=False,float_format="%.8f")
    d.aqi.value_counts().sort_index().rename_axis("aqi").reset_index(name="observations").to_csv(root/"results/aqi_frequency.csv",index=False)
    # Public Tableau-ready aggregate: no individual station names or raw records.
    states.loc[~states.low_sample_n_lt_5,["state_name","observations","mean_aqi","median_aqi","mean_co_ppm"]].to_csv(root/"tableau/jurisdiction_scatter.csv",index=False,float_format="%.8f")
    make_plots(d,s,states,root/"visualizations")
    return s

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raw",type=Path,default=Path("data/c4_epa_air_quality.csv"))
    p.add_argument("--log",type=Path,default=Path("data/modified_c4_epa_air_quality.csv"))
    p.add_argument("--out",type=Path,default=Path("."))
    a=p.parse_args()
    print(json.dumps(run(a.raw,a.log,a.out),indent=2))
