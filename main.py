from fastapi import FastAPI, HTTPException,Depends,Header
# javascript object signature and encryption - ye ek standard hai json data ko securely sign up ya fr encrypt karne ke liye JWT ke through use hota hai.
from jose import jwt
from datetime import datetime, timedelta, timezone

app=FastAPI()

SECRET_KEY="mysecret"

# encryption type algorithm jo secret key use karti hai 
ALGORITHM="HS256"

# create token
def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })
    # for create token
    token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token

#Login api token Generate
@app.post("/login")
def login(username:str,password:str):
    if username != "admin" or password!="1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid Username and Password"
        )
    token=create_token({
        "sub":username
    })
    return {
        "access_token":token
    }
    
# token verify
def verify_token(token:str=Header(None)):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
        return payload
    except:
        raise HTTPException(
            status_code=404,
            detail="Invalid or expired Token"
        )
        
# protected route

@app.get("/secure")
def secure_data(user=Depends(verify_token)):
    return {
        "message":"Secure data Accessed",
        "user":user
    }
    