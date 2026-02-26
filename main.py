from fastapi import FastAPI
from fastapi import UploadFile, File
app= FastAPI() 
#creating an instance of fastapi and storing it in app
#to run the server- in terminal (venv)-> uvicorn main:app --reload 
#here Unicorn is the server just like node

# a GET request route in fastapi app
@app.get("/")
def home():
    return {"message": "Server Running"}

@app.post("/detect")
async def detect(file: UploadFile=File(...)):
    return {"filename": file.filename}