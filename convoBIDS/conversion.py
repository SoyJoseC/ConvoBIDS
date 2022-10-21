import json
from fastapi import APIRouter
from convoBIDS import factory, loader
from protocols.conversors import Conversor as cv
from pydantic import BaseModel

conv = APIRouter()
active_plugin_name: str

with open("./config.json") as file:
    data = json.load(file)
    active_plugin_name = data["active"]["name"]
    
@conv.post("/conversors/select")
def conversor_select(name: str)->None:
    with open("./config.json") as file:
        data = json.load(file)
        data["active"]["name"]= name
        print(data["active"])
        print(data["active"]["name"])
        file.close()
        with open("./config.json", 'w') as f:
            json.dump(data, f, indent=2)
            f.close()

@conv.get("/conversors/active")
def get_active_conversor():
    with open("./config.json") as file:
        data = json.load(file)
        active_plugin_name = data["active"]["name"]
        return active_plugin_name
        
@conv.get("/conversors")
def conversors_list():    
    with open("./converters.json") as file:
        data = json.load(file)
        print(list(data.keys()))
        
        conversor_list = {
            "conversors": list(data.keys())
        }
        
        return conversor_list

with open("./converters.json") as file:
    data = json.load(file)

    # loader.load_plugins(data["plugins"])
    
    convSchema: BaseModel = loader.import_schema(data[active_plugin_name]["schema_location"])
    conversor = loader.import_module(data[active_plugin_name]["location"])
    conversor.initialize()
    ele = factory.create(active_plugin_name)
    @conv.post("/convert/")
    async def convert(conversor: ele.get_schema()):
        await ele.convert(**dict(conversor))

# @con.post("/convert/{name}")
# def convert(name:str,folder_name: str, origin: str, ***args, **kwargs):
    