from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# import os
# from dotenv import load_dotenv
from config import settings

app=FastAPI()

# load_dotenv()

# Allowed Origin(frontend url ke liye)
origins=settings.origins
# SECRET_KEY=os.getenv("SECRET_KEY")
# DB_URL=os.getenv("DB_URL")


# CORS Middleware add kar rhe hai
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, #allowed Frontend
    allow_credentials=True,
    allow_methods=["*"], # For all methods GET, POST, PUT, DELETE
    allow_headers=["*"]
)

@app.get("/")
def home():
    return{
        "message":"CORS ENABLE API"
    }