import subprocess
from fastapi import APIRouter

class Dcm2BidsConversor():
    o_dir: str
    i_dir: str
    json_dir: str
    schema
    
    def convert(o_dir, i_dir, json_dir):
        