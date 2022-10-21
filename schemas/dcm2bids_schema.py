from typing import Any
from pydantic import BaseModel

class Conversor(BaseModel):
    o_dir: str
    i_dir: str
    json_dir: str
    
    class Config:
        schema_extra = {
            "example": {
                "o_dir": "C:\\Users\\AD\\Documents\\proyectos\\python\\dcm_qa_nih-master\\bids_output\\",
                "i_dir": "C:\\Users\\AD\\Documents\\proyectos\\python\\dcm_qa_nih-master\\In\\",
                "json_dir": "C:\\Users\\AD\\Documents\\proyectos\\python\\dcm_qa_nih-master\\config.json"
            }
        }