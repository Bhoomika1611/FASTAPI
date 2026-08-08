from fastapi import FastAPI,UploadFile,File,HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil #shutil is a built-in module of python jo file or folder operation ke liye use hota hai means aap file ko copy kar sakte ho, move kara sakte ho, delete kar sakte ho or archive kar sakte h.

app=FastAPI()

# step-1 : Ensure uploads folder exist

UPLOAD_DIR="uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# step-2 : Static file setup
# URL: HTTP://127.0.0.1:8080/files/<file_name>
app.mount("/files",StaticFiles(directory=UPLOAD_DIR),name="files")

# step-3 : upload file api

@app.post("/upload")
def upload_file(file:UploadFile=File(...)):
    filename=file.filename
    file_path=os.path.join(UPLOAD_DIR,filename)
    
    if not filename:
        raise HTTPException(status_code=400, detail="File not selected")
    
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
        
        return {
            "message":"File uploaded successfully",
            "filename":filename,
            "file_url":f"http://127.0.0.1:8000/files/{filename}"
        }
        
# Step-4 : Get file URL API
@app.get("/files/{filename}")
def get_file(filename:str):
    file_path=os.path.join(UPLOAD_DIR,filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404,detail="File not found")
    
    return {
        "file_url":f"http://127.0.0.1:8000/files/{filename}"
    }
    
@app.get("/")
def home():
    return {
        "message":"file uploaded api running"
    }