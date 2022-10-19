from urllib import response
from fastapi import FastAPI
from fastapi.testclient import TestClient
from ..main import app


@app.get("/")
async def read_main():
    return {"msg": "Hello World"}


client = TestClient(app)


def test_conversors_list():
    response = client.get("/conversors")
    assert response.status_code == 200
    
def test_convert_select():
    response = client.post("/conversors/select/?name=jose", )
    assert response.status_code ==200
    
def convert_eeg_mne():
    ...
