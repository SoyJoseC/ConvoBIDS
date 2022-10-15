from typing import Protocol

class Scaffold(Protocol):
    input_dir: str
    output_dit: str

    def scaffold(self):
        """"Convert a given input DICOM folder structure into a BIDS structure to a given output folder"""