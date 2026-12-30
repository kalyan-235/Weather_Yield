from fastapi import APIRouter,Query,HTTPException
from backend.app.schemas.prediction import PredictionRequest
from backend.app.services import analytics
from ml.predict import predict
router=APIRouter(prefix='/api')
@router.get('/health')
def health(): return {'status':'ok','service':'Weather Yield API'}
@router.get('/overview')
def get_overview(): return analytics.overview()
@router.get('/regions')
def get_regions(): return analytics.regions()
@router.get('/trends')
def get_trends(): return analytics.trends()
@router.get('/crops')
def get_crops(): return analytics.crops()
@router.get('/data/quality')
def get_quality(): return analytics.quality()
@router.get('/data/preview')
def get_preview(limit:int=Query(25,ge=1,le=100)): return analytics.preview(limit)
@router.get('/models/metrics')
def get_metrics():
 from ml.evaluate import load_metrics
 m=load_metrics()
 if not m: raise HTTPException(503,'Train models first with python -m ml.train')
 return m
@router.post('/predict')
def get_prediction(body:PredictionRequest):
 try: return predict(body.model_dump())
 except ValueError as e: raise HTTPException(400,str(e))
