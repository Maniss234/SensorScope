from enum import Enum
from pydantic import BaseModel, Field
from fastapi import FastAPI

app = FastAPI()

class sensorType (str, Enum):
    temperature = "temperature"
    pressure = "pressure"
    vibration = "vibration"
    humidity = "humidity"

class DatasetCreate (BaseModel):
    filename : str = Field(min_length=1)
    description : str | None = None
    sensor_type : sensorType

class DatasetResponse(BaseModel):
    message: str
    dataset: DatasetCreate

@app.post("/datasets",
          response_model=DatasetResponse,
          status_code=201
)

def create_dataset (dataset : DatasetCreate):
    return {
        "message" : "Dataset registered successfully",
        "dataset" : dataset
    }

@app.get("/")
def home ():
    return {"message" : "Welcome to Sensorscope"}

@app.get("/health")
def health_check ():
    return {"status" : "Backend is running"}

@app.get("/datasets/{dataset_id}")
def get_dataset(dataset_id: int):
    return {
        "dataset_id": dataset_id,
        "filename": "sensor_data.csv"
    }

@app.get("/datasets")
def get_datasets (limit : int = 10, status : str = "all"):
    return {
        "limit" : limit,
        "status" : "all",
        "datasets" : []
    }