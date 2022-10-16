from asyncore import write
from fastapi import FastAPI
from convoBIDS.eeg_mne import eeg_mne
from convoBIDS.conversion import conv
from convoBIDS import factory, loader
import uvicorn
import json

app = FastAPI(
    title='ConvoBIDS API',
    description='ConvoBIDS API gathers a series of methods to convert no standarized neuroscience dataset to BIDS standard',
    version='0.0.1'
)

app.include_router(eeg_mne)
app.include_router(conv)


    
def main()->None:
    with open("./converters.json") as file:
        data = json.load(file)
        
        loader.load_plugins(data["plugins"])
        
if __name__ == "__main__":
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)        