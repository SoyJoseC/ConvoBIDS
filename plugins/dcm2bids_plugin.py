import subprocess
from typing import Optional
from schemas.dcm2bids_schema import Conversor
from convoBIDS import factory
from pydantic import BaseModel
class Dcm2BidsConversor():
    schema: Optional[BaseModel] 
    def __init__(self) -> None:
        self.schema = Conversor
    
    def scaffold(self,o_dir):
        subprocess.run(['dcm2bids_scaffold', o_dir])
    
    def convert(self,o_dir: str, i_dir: str, json_dir: str):
        # self.scaffold(o_dir)
        # subprocess.run(["dcm2bids", "-d", i_dir, "-p", "ID01", "-c", json_dir])
        print('dcm running')
        
    def get_schema(self):
        return self.schema
    
def initialize() -> None:
    factory.register("dcm2bids", Dcm2BidsConversor) #type: ignore
        