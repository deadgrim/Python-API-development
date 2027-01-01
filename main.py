# py -3 -m venv <name> (this command creates a virtual environment)
# View -> Command Palette -> Search
# Python Select Interpreter -> venv\Scripts\python.exe

# Open the virtual environment in the terminal as well
# venv\Scripts\activate.bat

# pip install fastapi[all] (installing fastapi)
from fastapi import FastAPI

app = FastAPI() # instance of FastApi
# path operation
@app.get("/monkey") # decorator (turns the below function into an actual path operation)
def root():
    return {"message": "I'm Monkey D. Luffy I'm gonna be King of the Pirates"}

# to get our API
# in the terminal give this command
# uvicorn <file name>:<instance name>
# uvicorn <file name>:<instance name> --reload (for a development environment)