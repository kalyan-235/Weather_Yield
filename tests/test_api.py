from fastapi.testclient import TestClient
from backend.app.main import app
def test_health():
 with TestClient(app) as c: assert c.get('/api/health').json()['status']=='ok'
def test_overview():
 with TestClient(app) as c:
  r=c.get('/api/overview'); assert r.status_code==200 and r.json()['regions']>=5
def test_regions():
 with TestClient(app) as c: assert len(c.get('/api/regions').json())>=5
def test_prediction_cors():
 payload={'crop':'Rice','region':'Anakapalle','rainfall_mm':130,'temperature_c':28,'humidity_pct':72,'soil_ph':6.5,'soil_moisture_pct':55,'month':7}
 origin='http://localhost:5173'
 with TestClient(app) as c:
  preflight=c.options('/api/predict',headers={'Origin':origin,'Access-Control-Request-Method':'POST','Access-Control-Request-Headers':'content-type'})
  assert preflight.status_code==200
  assert preflight.headers['access-control-allow-origin']==origin
  response=c.post('/api/predict',json=payload,headers={'Origin':origin})
  assert response.status_code==200
  assert response.headers['access-control-allow-origin']==origin
  assert response.json()['predicted_yield_tonnes_ha']>=0
def test_incompatible_model_is_retrained(monkeypatch):
 from ml import predict as prediction
 import ml.train
 loads=[]
 retrains=[]
 def load_model(_):
  loads.append(True)
  if len(loads)==1: raise ModuleNotFoundError("No module named '_loss'",name='_loss')
  return {'model':'refreshed'}
 monkeypatch.setattr(prediction.joblib,'load',load_model)
 monkeypatch.setattr(ml.train,'train',lambda:retrains.append(True))
 assert prediction.load_model()=={'model':'refreshed'}
 assert len(loads)==2
 assert retrains==[True]
