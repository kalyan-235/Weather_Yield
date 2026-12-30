import json
from ml.data_pipeline import ROOT
def load_metrics():
 p=ROOT/'ml/saved_models/metrics.json'
 return json.loads(p.read_text()) if p.exists() else {}
