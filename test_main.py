from fastapi.testclient import TestClient
from main import app


client=TestClient(app)

# Test Home API
def test_home():
    response=client.get("/")
    # check status code
    assert response.status_code==200
    # check response data
    assert response.json() == {"message":"Hello Bhoomika"}
    
# Test add api
def test_add():
    response=client.get("/add?a=20&b=45")
    # check status code
    assert response.status_code==200
    #check response data
    assert response.json()=={"result":65}
    