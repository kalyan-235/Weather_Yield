from pathlib import Path
import joblib,pandas as pd
from ml.data_pipeline import ROOT
P=ROOT/'ml/saved_models/yield_model.joblib'
def load_model():
    if not P.exists():
        from ml.train import train
        train()
    try:
        return joblib.load(P)
    except ModuleNotFoundError:
        from ml.train import train
        train()
        return joblib.load(P)

def predict(d):
    b=load_model()
    if d['crop'] not in b['crop_codes'] or d['region'] not in b['region_codes']: raise ValueError('Select a crop and region present in the dataset.')
    rain,temp,hum=d['rainfall_mm'],d['temperature_c'],d['humidity_pct']
    row={'rainfall_mm':rain,'temperature_c':temp,'humidity_pct':hum,'soil_ph':d['soil_ph'],'soil_moisture_pct':d['soil_moisture_pct'],'latitude':d.get('latitude',17.5),'longitude':d.get('longitude',78.5),'month':d['month'],'rain_temp_index':rain*(1+max(temp,0)/100),'humidity_temp_index':hum*temp/100,'crop_code':b['crop_codes'][d['crop']],'region_code':b['region_codes'][d['region']]}
    value=float(b['model'].predict(pd.DataFrame([row])[b['features']])[0])
    return {'predicted_yield_tonnes_ha':round(max(0,value),3),'unit':'tonnes/ha','crop':d['crop'],'region':d['region'],'notice':'Prototype estimate from synthetic demo data'}
