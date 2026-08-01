from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos=[]

class TodoModel(BaseModel):
    id:int
    title:str
    completed:bool
    
# Send data or create data
@app.post("/create-todo")
def create_todo(todo:TodoModel):
    todos.append(todo)
    return {"message":"TODO Added","data":todo}

# get all the data
@app.get("/get-todos")
def get_todos():
    return todos

# get specific data by using path parameters
@app.get("/get-one-todo/{todo_id}")
def get_one_todo(todo_id:int):
    for todo in todos:
        if todo.id==todo_id:
            return todo
        
    return {"error":"Todo not found"}

# update data
@app.put("/update-todo/{todo_id}")
def update_todo(todo_id:int,updated_todo:TodoModel):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos[index]=updated_todo
            return{
                "message":"Data Updated",
                "data":updated_todo
            }
    return {"error":"Todo not found"}

# delete data
@app.delete("/delete-todo/{todo_id}")
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos.pop(index)
            return {"message":"Data Deleted"}
    return {"errror":"Todo not found"}