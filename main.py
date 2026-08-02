import sqlite3
from fastapi import FastAPI

app=FastAPI()

# connect database
conn=sqlite3.connect("test.db",check_same_thread=False)

# cursor sql query ko run karega
cursor=conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS todos(
        id INTEGER PRIMARY KEY,
        title TEXT,
        completed TEXT
    )
""")

# save the changes
conn.commit()

@app.get("/")
def home():
    return {
        "message":"SQLite Connected fine"
    }