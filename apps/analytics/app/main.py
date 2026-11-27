from datetime import datetime
from statistics import mean
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI(title='InsureCore Claims Analytics',version='1.0.0')
class Claim(BaseModel):status:str;requested_amount:float=0;approved_amount:float|None=None;created_at:datetime|None=None
class Payload(BaseModel):claims:list[Claim]=[]
@app.get('/health')
def health():return {'status':'ok','service':'claims-analytics'}
@app.post('/summary')
def summary(payload:Payload):
 claims=payload.claims;statuses={}
 for c in claims:statuses[c.status]=statuses.get(c.status,0)+1
 durations=[(datetime.now(c.created_at.tzinfo)-c.created_at).total_seconds()/3600 for c in claims if c.created_at]
 return {'total_claims':len(claims),'approved':statuses.get('approved',0),'rejected':statuses.get('rejected',0),'settled':statuses.get('settled',0),'average_requested':round(mean([c.requested_amount for c in claims]),2) if claims else 0,'by_status':statuses,'average_age_hours':round(mean(durations),2) if durations else None,'informational_only':True}
