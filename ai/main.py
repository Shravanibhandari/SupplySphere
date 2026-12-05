from fastapi import FastAPI
from pydantic import BaseModel, Field
app=FastAPI()
class Item(BaseModel):
    id:int
    name:str
    stock:int=Field(ge=0)
    reserved:int=Field(ge=0)
class Input(BaseModel):
    items:list[Item]
@app.get('/health')
def health(): return {'ok':True}
@app.post('/plan')
def plan(data:Input):
    return [{'item':i.name,'available':i.stock-i.reserved,'reorder_point':50,'shortage':max(0,50-i.stock+i.reserved)} for i in data.items]

class Forecast(BaseModel):
    demand_history:list[float]=Field(min_length=1,max_length=365)
    lead_days:int=Field(ge=1,le=365)
    safety_stock:float=Field(ge=0)
    available:float=Field(ge=0)
    daily_capacity:float=Field(gt=0)
@app.post('/forecast')
def forecast(d:Forecast):
    if any(x<0 for x in d.demand_history):
        from fastapi import HTTPException
        raise HTTPException(422,'Negative demand')
    avg=sum(d.demand_history)/len(d.demand_history)
    demand=avg*d.lead_days
    return {'daily_forecast':round(avg,2),'reorder_point':round(demand+d.safety_stock,2),'shortage':round(max(0,demand+d.safety_stock-d.available),2),'capacity_shortfall':round(max(0,demand-d.daily_capacity*d.lead_days),2),'assumption':'Historical daily mean; constant lead time and capacity'}
