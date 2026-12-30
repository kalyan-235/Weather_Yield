import pandas as pd
from ml.data_pipeline import ROOT,PROCESSED,clean_data
def data(): return pd.read_csv(PROCESSED,parse_dates=['date']) if PROCESSED.exists() else clean_data()
def overview():
 d=data(); return {'records':len(d),'regions':int(d.region.nunique()),'crops':int(d.crop.nunique()),'average_yield':round(float(d.yield_tonnes_ha.mean()),2),'average_rainfall':round(float(d.rainfall_mm.mean()),1),'average_temperature':round(float(d.temperature_c.mean()),1),'synthetic':True}
def regions():
 d=data(); return d.groupby('region').agg(latitude=('latitude','mean'),longitude=('longitude','mean'),average_yield=('yield_tonnes_ha','mean'),average_rainfall=('rainfall_mm','mean'),average_temperature=('temperature_c','mean'),records=('crop','size')).reset_index().round(3).to_dict('records')
def trends():
 d=data(); x=d.groupby(d.date.dt.to_period('M')).agg(yield_tonnes_ha=('yield_tonnes_ha','mean'),rainfall_mm=('rainfall_mm','mean'),temperature_c=('temperature_c','mean')).reset_index(); x['month']=x.date.astype(str); return x.drop(columns='date').round(3).to_dict('records')
def crops():
 d=data(); return d.groupby('crop').agg(average_yield=('yield_tonnes_ha','mean'),average_rainfall=('rainfall_mm','mean'),records=('crop','size')).reset_index().round(3).to_dict('records')
def quality():
 d=data(); return {'rows':len(d),'columns':len(d.columns),'missing_values':int(d.isna().sum().sum()),'duplicate_rows':int(d.duplicated().sum()),'columns_list':list(d.columns)}
def preview(limit=25):
 d=data().head(limit).copy(); d.date=d.date.astype(str); return d.round(3).to_dict('records')
