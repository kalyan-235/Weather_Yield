from pydantic import BaseModel,Field
class PredictionRequest(BaseModel):
    crop:str
    region:str
    rainfall_mm:float=Field(ge=0,le=2000)
    temperature_c:float=Field(ge=-10,le=60)
    humidity_pct:float=Field(ge=0,le=100)
    soil_ph:float=Field(ge=0,le=14)
    soil_moisture_pct:float=Field(ge=0,le=100)
    month:int=Field(ge=1,le=12)
    latitude:float=Field(default=17.5,ge=-90,le=90)
    longitude:float=Field(default=78.5,ge=-180,le=180)
