from fastapi import FastAPI
import ollama 
from pydantic import BaseModel



app = FastAPI()

class data_input(BaseModel):
    worker_id : int
    machine_id: int
    task_done : str
    parts_used : str
'''
@app.get("/")
def read_root():
    return {"message": "Welcome to my local API! mewo"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query_parameter": q}
'''

@app.post("/input")
def take_input(item:data_input):
    
    return {
        "input ": item
    }