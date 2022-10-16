import importlib
import json
from socket import fromfd
from fastapi import APIRouter
from convoBIDS import factory, loader
from protocols.conversors import Conversor as cv
from pydantic import BaseModel
from abc import ABC, abstractmethod
from typing import Optional
from fastapi import Depends, FastAPI
import mne
from mne.datasets import eegbci
from mne_bids import write_raw_bids, BIDSPath, print_dir_tree
from mne_bids.stats import count_events
from typing import List
import os.path as op
import shutil
from abc import ABC
from schemas.eeg_mne_schema import Conversor
conv = APIRouter()
active_plugin_name: str

with open("./config.json") as file:
    data = json.load(file)
    active_plugin_name = data["active"]["name"]

with open("./converters.json") as file:
    data = json.load(file)

    # loader.load_plugins(data["plugins"])
    
    convSchema: BaseModel = loader.import_schema(data[active_plugin_name]["schema_location"])
    conversor = loader.import_module(data[active_plugin_name]["location"])
    conversor.initialize()
    ele = factory.create(active_plugin_name)
    @conv.post("/convert-test/")
    async def convert(conversor: Conversor):
       await ele.convert(**dict(conversor)) 

# @con.post("/convert/{name}")
# def convert(name:str,folder_name: str, origin: str, ***args, **kwargs):
    