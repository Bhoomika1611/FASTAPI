from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel

app = FastAPI()

# status code
@app.post("/create_user",status_code=status.HTTP_201_CREATED)
def create_user():
    return {
        "message":"User created"
    }

# custom responses
@app.get("/get_user")
def get_user():
    return {
        "status":"Success",
        "message":"User Fetched",
        "data":{
            "name":"Bhoomika",
            "age":22
        }
    }
    
# error handling basics
@app.get("/get_one_user/{user_id}")
def get_user(user_id:int):
    if user_id!=1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User Not found"
        )
    return {
        "id":1,
        "name":"Bhoomika"
    }
    
