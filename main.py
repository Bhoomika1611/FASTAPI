from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base,Session
from fastapi import FastAPI,Depends

app=FastAPI()

# use sqlite database for storing data
DATABASE_URL="sqlite:///./test.db"

# engine ke through db connect karenge
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# session db me operation handle karenge
SessionLocal=sessionmaker(bind=engine)

# models ke liye base class create karenge
Base = declarative_base()

# model created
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
        
@app.get("/")
def home(db:Session=Depends(get_db)):
    return {
        "message":"DB connected fine"
    }