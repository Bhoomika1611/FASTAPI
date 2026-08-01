from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int
    password:str
    
class UserResponse(BaseModel):
    name:str
    age:int
    
@app.get("/get_user",response_model=UserResponse)
def get_user():
    return {
        "name":"Bhoomika",
        "age":21,
        "password":"123456"
    }

