from decimal import Decimal, ROUND_HALF_UP
from fastapi import FastAPI
from pydantic import BaseModel, Field
app=FastAPI(title='InsureCore Premium Engine',version='1.0.0')
class Calculation(BaseModel):
 insured_value:Decimal=Field(gt=0)
 base_rate:Decimal=Field(gt=0,le=1)
 deductible:Decimal=Field(ge=0)
 risk_factor:Decimal=Field(gt=0,le=10)
@app.get('/health')
def health():return {'status':'ok','service':'premium-engine'}
@app.post('/calculate')
def calculate(req:Calculation):
 raw=req.insured_value*req.base_rate*req.risk_factor
 deductible_discount=min(req.deductible*Decimal('0.0005'),raw*Decimal('0.10'))
 premium=max(Decimal('100'),raw-deductible_discount).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
 return {'premium':str(premium),'currency':'INR','formula_version':'1.0','breakdown':{'base':str(raw.quantize(Decimal('0.01'))),'deductible_discount':str(deductible_discount.quantize(Decimal('0.01')))}}
