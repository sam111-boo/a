from fastapi import FastAPI
from pydantic import BaseModel
import ollama

payload_1 = {}

templates = [{
  "worker_id": "str",
  "machine_id": "str",
  "task_done": "str",
  "parts_used": ["str"]
},{
  "inspector_id": "str",
  "location": "str",
  "hazard_type": "str",
  "severity": "str",
  "immediate_action": "str"
},{
  "driver_id": "str",
  "action": "str",
  "material_description": "str",
  "project_code": "str",
  "vehicle_id": "str"
}]

sample_output = [{ 
  "field_1": {
    "value": "09",
    "confidence": 0.95,
    "note": "normal"
  },
  "field_2": {
    "value": "Toi betonia",
    "confidence": 0.88,
    "note": "normal"
  },
  "field_3": {
    "value": "betoni",
    "confidence": 0.80,
    "note": "normal"
  },
  "field_4": {
    "value": "M-123",
    "confidence": 0.45,
    "note": "ambiguous"
  },
  "field_5": {
    "value": None,
    "confidence": 0.10,
    "note": "missing"
  },
  "missing_fields": ["vehicle_id"],
  "low_confidence_fields": ["project_code"],
  "summary" : "mention here in short who did what and what"
}
] 

app = FastAPI()

class Data_inspector(BaseModel):
    inspector_id: str
    location: str
    hazard_type: str
    severity: str
    immediate_action: str

@app.post("/inspector")
async def receive_inspector(payload: Data_inspector):
    print(payload.inspector_id, payload.location)
    return {"message": "JSON received successfully", "data": payload}

class Data_driver(BaseModel):
    driver_id: str
    action: str
    material_description: str
    project_code: str
    vehicle_id: str

@app.post("/driver")
async def receive_driver(payload: Data_driver):
    print(payload.driver_id, payload.action)
    return {"message": "JSON received successfully", "data": payload}




# 1. Define the data structure your system expects
class Data_maintenance(BaseModel):
    worker_id: int
    machine_id: str
    task_done: str
    parts_used: list[str]

# 2. Create the endpoint to receive the JSON payload
@app.post("/maintenance")
async def receive_json(payload: Data_maintenance):
    # 'payload' is already a Python dictionary-like object here
    '''    print(payload.worker_id, payload.machine_id)
    return {"message": "JSON received successfully", "data": payload}
    '''
    global payload_1
    payload_1 = payload
    response = ollama.generate(
    model='llama3', 
    prompt=f'{payload_1.json()} is the input data and {templates} are the templates. match the input data to the right template and return in json format check the output format from{sample_output} return ONLY the json and nothing else ')
    return {"message": "JSON received successfully", "data": response['response']}






'''

response = ollama.generate(
    model='llama3', 
    prompt=f'{payload_1} is the input data and {templates} are the templates. match the input data to the right template and return in json format check the output format from{sample_output} return ONLY the json and nothing else '
)

print(response['response'])
'''