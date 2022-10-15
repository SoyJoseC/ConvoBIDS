from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/")
async def read_main():
    return {"msg": "Hello World"}


client = TestClient(app)


def test_convert_group_studies():
    response = client.get("/convert-group-studies/")
    assert response.status_code == 404
    
