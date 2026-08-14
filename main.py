from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

# Allowed Origin(frontend url ke liye)

origins=[
    "http://localhost:5173"
]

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