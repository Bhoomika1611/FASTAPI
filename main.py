from fastapi import FastAPI,status,HTTPException,Request
from fastapi.responses import JSONResponse

app=FastAPI()

# custom Exception
class UserNotFoundException(Exception):
    def __init__(self,name:str):
        self.name=name
        
# global exception handler     
@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request:Request,exc:UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message":f"User {exc.name} not found"
        }
    )
    
        
@app.get("/get_user/{name}")
def get_user(name:str):
    if name!="Bhoomika":
        raise UserNotFoundException(name)
    
    return {
        "name":name
    }

#HTTPException
# @app.get("/get_users/{user_id}")
# def get_user(user_id:int):
#     if user_id!=1:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )
#     return {
#         "id":1,
#         "name":"Bhoomika"
#     }
    

