from fastapi.testclient import TestClient
from main import app
c=TestClient(app)
def test_plan():
    assert c.post('/plan',json={'items':[{'id':1,'name':'Steel','stock':60,'reserved':20}]}).json()[0]['shortage']==10
def test_invalid():
    assert c.post('/plan',json={'items':[{'id':1,'name':'Steel','stock':-1,'reserved':0}]}).status_code==422

def test_forecast():
    r=c.post('/forecast',json={'demand_history':[10,20,30],'lead_days':3,'safety_stock':5,'available':40,'daily_capacity':15})
    assert r.status_code==200
    assert r.json()['shortage']==25
    assert r.json()['capacity_shortfall']==15

def test_forecast_negative():
    assert c.post('/forecast',json={'demand_history':[-1],'lead_days':3,'safety_stock':5,'available':40,'daily_capacity':15}).status_code==422
