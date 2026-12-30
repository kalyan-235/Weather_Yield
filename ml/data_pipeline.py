from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'dataset/raw/weather_yield_demo.csv'
PROCESSED=ROOT/'dataset/processed/weather_yield_clean.csv'
REQUIRED=['date','region','latitude','longitude','crop','rainfall_mm','temperature_c','humidity_pct','soil_ph','soil_moisture_pct','yield_tonnes_ha']
def clean_data():
    df=pd.read_csv(RAW); df.columns=[c.strip().lower() for c in df.columns]
    missing=sorted(set(REQUIRED)-set(df.columns))
    if missing: raise ValueError(f'Missing columns: {missing}')
    df['date']=pd.to_datetime(df['date'],errors='coerce')
    for c in REQUIRED[2:4]+REQUIRED[5:]: df[c]=pd.to_numeric(df[c],errors='coerce')
    df=df.dropna(subset=REQUIRED).drop_duplicates().copy()
    df['month']=df.date.dt.month
    df['rain_temp_index']=df.rainfall_mm*(1+df.temperature_c.clip(lower=0)/100)
    df['humidity_temp_index']=df.humidity_pct*df.temperature_c/100
    df=df.sort_values('date').reset_index(drop=True)
    PROCESSED.parent.mkdir(parents=True,exist_ok=True); df.to_csv(PROCESSED,index=False)
    return df
