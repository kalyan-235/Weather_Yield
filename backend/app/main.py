from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routes.api import router
from backend.app.config import FRONTEND_ORIGINS
from ml.predict import load_model
from ml.train import train
from ml.data_pipeline import PROCESSED,ROOT
MODEL=ROOT/'ml/saved_models/yield_model.joblib'
@asynccontextmanager
async def lifespan(app):
    if not PROCESSED.exists() or not MODEL.exists():
        train()
    load_model()
    yield
app=FastAPI(title='Weather Yield API',version='1.1.0',description='Weather and agricultural yield analytics prototype',lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=FRONTEND_ORIGINS,allow_credentials=True,allow_methods=['*'],allow_headers=['*'])
app.include_router(router)
@app.get('/')
def root(): return {'message':'Weather Yield API is running','docs':'/docs'}
