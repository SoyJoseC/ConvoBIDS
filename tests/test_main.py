from urllib import response
from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app
import json

# app = FastAPI()

client = TestClient(app)

def test_get_active_conversor():
    response = client.get("/conversors/active")
    assert response.status_code == 200

def test_conversors_list():
    response = client.get("/conversors")
    assert response.status_code == 200
    
def test_convert_select():
    response = client.post("/conversors/select?name=sdf")
    client.post("/conversors/select?name=eeg_mne")
    assert response.status_code == 200
    
def test_convert_eeg_mne():
    data = {
                "folder_name": "lab_study_1",
                "origin": "C:\\Users\\AD\\mne_data\\MNE-eegbci-data",
                "subjects": [1,2,5],
                "powerlinefreq": 50,
                "runs_amount": 14,
                "task": "MotorImagery",
                "session": "01"
            }
    response = client.post("/convert/", json=data)
    assert response.status_code ==200
    
def test_dcm2bids():
    
    with open("./config.json") as file:
        data = json.load(file)
        data["active"]["name"]= "dcm2bids"
        print(data["active"])
        print(data["active"]["name"])
        file.close()
        with open("./config.json", 'w') as f:
            json.dump(data, f, indent=2)
            f.close()
    
    _data = {
                "o_dir": "C:\\Users\\AD\\Documents\\proyectos\\python\\dcm_qa_nih-master\\bids_output\\",
                "i_dir": "C:\\Users\\AD\\Documents\\proyectos\\python\\dcm_qa_nih-master\\In\\",
                "json_dir": "C:\\Users\\AD\\Documents\\proyectos\\python\\dcm_qa_nih-master\\config.json"
            }
    response = client.post("/convert/", json=_data)
    # client.post("/conversors/select?name=eeg_mne")
    assert response.status_code == 200
