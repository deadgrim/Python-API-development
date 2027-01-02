# py -3 -m venv <name> (this command creates a virtual environment)
# View -> Command Palette -> Search
# Python Select Interpreter -> venv\Scripts\python.exe

# Open the virtual environment in the terminal as well
# venv\Scripts\activate.bat

# pip install fastapi[all] (installing fastapi)
from fastapi import FastAPI
from fastapi.params import Body

app = FastAPI() # instance of FastApi
# path operation
# Request Get method url : "/"
@app.get("/") # decorator (turns the below function into an actual path operation)
def root():
    return {"message": "Welcome !!!"}
# get is the http request method
# / is the path

# to get our API
# in the terminal give this command
# uvicorn <file name>:<instance name>
# uvicorn <file name>:<instance name> --reload (for a development environment)

@app.get("/posts")
def get_post():
    # logic for retrieving post data
    return {"data":"This is your post details"}

@app.get("/onePiece")
def luffy():
    return {"quote":"As long as I live there are infinte chances!"}
# fastapi fetches the first match
# the order does matters

# Postman
# A tool that allows us to construct our own http request

# Request post method
@app.post("/createposts")
def create_post(payload: dict = Body(...)): # extracting data from the body
    # Extracts all of the fields from the body,convert it into a python dict
    # and store it inside the variable namd payload
    print(payload)
    return {"new_post":f"title {payload['title']} content {payload['content']}"}