from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# FastAPI app
app = FastAPI()

# Pydantic model to take input
class Calculation(BaseModel):
    num1: float
    num2: float

@app.get("/")
def home():
    return {"message": "Welcome to Simple Calculator API"}

@app.post("/add")
def add(calc: Calculation):
    return {"result": calc.num1 + calc.num2}

@app.post("/subtract")
def subtract(calc: Calculation):
    return {"result": calc.num1 - calc.num2}

@app.post("/multiply")
def multiply(calc: Calculation):
    return {"result": calc.num1 * calc.num2}

@app.post("/divide")
def divide(calc: Calculation):
    if calc.num2 == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    return {"result": calc.num1 / calc.num2}
