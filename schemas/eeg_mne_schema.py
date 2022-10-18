from typing import Any
from pydantic import BaseModel

class Conversor(BaseModel):
    folder_name: str
    origin: str
    subjects: list[int]
    powerlinefreq: int
    runs_amount: int
    task: str
    session: str

    class Config:
        schema_extra = {
            "example": {
                "folder_name": "lab_study_1",
                "origin": "C:\\Users\\AD\\mne_data\\MNE-eegbci-data",
                "subjects": [1,2,5],
                "powerlinefreq": 50,
                "runs_amount": 14,
                "task": "MotorImagery",
                "session": "01"
            }
        }

# class Conversor(BaseModel):
#     arguments: dict[Any, Any]