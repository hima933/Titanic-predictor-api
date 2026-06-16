from fastapi import FastAPI,Request,Form
import pickle
from model import PassengerInput
import numpy as np
import pandas as pd
import sklearn
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os
app = FastAPI()

templates = Jinja2Templates(directory="templates")

#for connecting to html files
@app.get("/template", response_class=HTMLResponse)
async def read_template(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="user.html"
    )
#for connecting to css files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def welcome():
    return {"message": "Welcome to the Titanic Predictor API!"}

#load model
with open('titanic_model.pkl','rb')as f:
    model=pickle.load(f)

@app.post("/predict", response_class=HTMLResponse)
async def predict_survival(
    request: Request,
    Pclass: int = Form(...),
    Sex: int = Form(...),
    Age: float = Form(...),
    Fare: float = Form(...)
):
    input_data = [[Pclass, Sex, Age, Fare]]

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        result = "You would have survived ✅"
    else:
        result = "You would not have survived ❌"

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={"result": result}
    )