import json
import sys
import tempfile
import unittest
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from analysis import describe,load_inputs,summarize,META

class AnalysisTests(unittest.TestCase):
    def fixture(self):
        raw=pd.DataFrame({"date_local":["2018-01-01"]*5,"state_name":["A"]*5,
            "county_name":["B"]*5,"city_name":["C"]*5,"local_site_name":["1","2","3","4","5"],
            "parameter_name":["Carbon monoxide"]*5,"units_of_measure":["Parts per million"]*5,
            "aqi":[0,1,2,3,20],"arithmetic_mean":[0,.1,.2,.3,2.]})
        log=raw[META].assign(aqi_log=np.log1p(raw.aqi))
        return raw,log

    def test_transform_and_outlier(self):
        raw,log=self.fixture()
        with tempfile.TemporaryDirectory() as t:
            r,l=Path(t)/"raw.csv",Path(t)/"log.csv"
            raw.to_csv(r,index=False); log.to_csv(l,index=False)
            d,e=load_inputs(r,l)
            s,states,flagged=summarize(d,e)
            self.assertAlmostEqual(e,0)
            self.assertEqual(flagged.sum(),1)
            self.assertEqual(states.observations.sum(),5)

    def test_alignment_guard(self):
        raw,log=self.fixture()
        log.loc[0,"county_name"]="wrong"
        with tempfile.TemporaryDirectory() as t:
            r,l=Path(t)/"raw.csv",Path(t)/"log.csv"
            raw.to_csv(r,index=False);log.to_csv(l,index=False)
            with self.assertRaises(ValueError):load_inputs(r,l)

    def test_sample_std(self):
        s=pd.Series([1,2,3])
        self.assertAlmostEqual(describe(s)["std_sample"],np.std(s,ddof=1))
        self.assertEqual(describe(s)["median"],2)

    def test_published_outputs(self):
        s=json.loads((ROOT/"results/summary.json").read_text())
        counts=pd.read_csv(ROOT/"results/aqi_frequency.csv")
        states=pd.read_csv(ROOT/"results/jurisdiction_summary.csv")
        self.assertEqual(counts.observations.sum(),s["observations"])
        self.assertEqual(states.observations.sum(),s["observations"])
        self.assertAlmostEqual((counts.aqi*counts.observations).sum()/s["observations"],s["aqi"]["mean"])
        self.assertEqual(s["iqr_screen"]["flagged"]+s["iqr_screen"]["retained"],s["observations"])
        self.assertEqual(len(states),s["jurisdictions"])

if __name__=="__main__": unittest.main()
