from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base,Session
from fastapi import FastAPI,Depends,HTTPException

app=FastAPI()

# use sqlite database for storing data
DATABASE_URL="sqlite:///./test.db"

# engine ke through db connect karenge
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# session (DB operation ke liye)
SessionLocal=sessionmaker(bind=engine)

# models ke liye base class create karenge
Base = declarative_base()

# model created for table
class Todo(Base):
    __tablename__="todos"
    
    id= Column(Integer,primary_key=True,index=True)
    title=Column(String)
    completed=Column(String)
    
# table create karna database me
Base.metadata.create_all(bind=engine)

# dependency function to get db session
def get_db():
    db=SessionLocal() # new db session create karenge
    try:
        yield db # return api session
    finally:
        db.close() # request complete hone ke baad session close karenge

# create API      
@app.post("/create_todo")
def create_todo(title:str,db:Session=Depends(get_db)):
    todo=Todo(title=title,completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message":"Todo Created",
        "data":todo
    }
    
# read all data
@app.get("/get_todos")
def get_todos(db:Session=Depends(get_db)):
    todos=db.query(Todo).all()
    return {
        "Total":len(todos),
        "data":todos
    }
    
# read single data
@app.get("/get_one_todo/{todo_id}")
def get_one_todo(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    
    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")
    
    return todo

# update data
@app.put("/update_todo/{todo_id}")
def update_todo(todo_id:int,title:str,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    
    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")
    
    todo.title=title
    
    db.commit()
    db.refresh(todo)
    
    return{
        "message":"Todo Updated",
        "data":todo
    }
    
# delete data
@app.delete("/delete_todo/{todo_id}")
def delete_todo(todo_id:int,db:Session=Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    
    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")
    
    db.delete(todo)
    db.commit()
    
    return{
        "message":"Todo Deleted"
    }