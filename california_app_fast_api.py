import joblib
import numpy as np
import sklearn
from fastapi import FastAPI,UploadFile,File
import uvicorn  # It is a server to run FastAPI

app = FastAPI()

loaded_model = joblib.load("california1.joblib")
Model = loaded_model["model"]
cols = loaded_model["columns"]

@app.get("/")
def greet1():
    return ("Welcome")

@app.get("/predict")
def predict(MedInc:float,HouseAge:float,AveRooms:float,
            Population:float,AveOccup:float,Latitude:float):
    input_data = [[MedInc,HouseAge,AveRooms,
                   Population,AveOccup,Latitude]]
    prediction = Model.predict(input_data)
    return (f"The Predicted value is {round(prediction[0],4)}")

if __name__ == "__main__":
    uvicorn.run(app,host = "0.0.0.0",port = 8000)