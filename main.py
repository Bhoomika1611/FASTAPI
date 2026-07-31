from fastapi import FastAPI

app = FastAPI()

#path parameters
@app.get("/item/{item_id}")
def get_item(item_id:int):
    return {"item":item_id}

#Query parameters
@app.get("/items")
def get_items(name:str=None):
    return {"item":name}

@app.get("/mobiles")
def get_items(name:str=None,price:int=0):
    return {"mobile":name,"price":price}
