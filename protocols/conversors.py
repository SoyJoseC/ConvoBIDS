from typing import Protocol

class Conversor(Protocol):
    input_dir: str
    output_dir: str

    def convert(self):
        """Convert a given input DICOM folder into a BIDS dataset to a given output folder."""
        
    def get_schema(self):
        """Return a schema(BaseModel) containing a description of the paramaeters needed."""