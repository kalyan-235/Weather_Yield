from pathlib import Path
import json, joblib
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from ml.data_pipeline import ROOT,clean_data
FEATURES=['rainfall_mm','temperature_c','humidity_pct','soil_ph','soil_moisture_pct','latitude','longitude','month','rain_temp_index','humidity_temp_index','crop_code','region_code']
def train():
    df=clean_data(); crops=sorted(df.crop.unique()); regions=sorted(df.region.unique())
    df['crop_code']=df.crop.map({v:i for i,v in enumerate(crops)}); df['region_code']=df.region.map({v:i for i,v in enumerate(regions)})
    split=int(len(df)*.8); tr,te=df.iloc[:split],df.iloc[split:]
    X,y=tr[FEATURES],tr.yield_tonnes_ha; Xt,yt=te[FEATURES],te.yield_tonnes_ha
    models={'Random Forest':RandomForestRegressor(n_estimators=140,min_samples_leaf=2,random_state=42,n_jobs=-1),'Hist Gradient Boosting':HistGradientBoostingRegressor(max_iter=120,learning_rate=.08,random_state=42)}
    fitted={}; metrics={}
    for name,m in models.items():
        m.fit(X,y); pred=m.predict(Xt); metrics[name]={'mae':float(mean_absolute_error(yt,pred)),'rmse':float(mean_squared_error(yt,pred)**.5),'r2':float(r2_score(yt,pred))}; fitted[name]=m
    best=min(metrics,key=lambda n:metrics[n]['mae']); out=ROOT/'ml/saved_models'; out.mkdir(parents=True,exist_ok=True)
    joblib.dump({'model':fitted[best],'features':FEATURES,'crop_codes':{v:i for i,v in enumerate(crops)},'region_codes':{v:i for i,v in enumerate(regions)}},out/'yield_model.joblib')
    meta={'best_model':best,'metrics':metrics,'rows':len(df),'train_rows':len(tr),'test_rows':len(te),'features':FEATURES,'data_notice':'Synthetic demonstration dataset'}
    (out/'metrics.json').write_text(json.dumps(meta,indent=2)); (ROOT/'reports/model_metrics.json').write_text(json.dumps(meta,indent=2)); return meta
if __name__=='__main__': print(json.dumps(train(),indent=2))
