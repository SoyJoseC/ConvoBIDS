"""API extension that adds a eeg converter.
"""
from dataclasses import dataclass
from msilib import schema
from optparse import Option
from convoBIDS import factory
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

from mne_bids import (write_raw_bids, BIDSPath,
                    get_anonymization_daysback, make_report,
                    print_dir_tree)
from mne_bids.stats import count_events
from pyparsing import original_text_for
from schemas.eeg_mne_schema import Conversor

# class Conversor(BaseModel):
#     folder_name: str
#     origin: str
#     subjects: list[int]
#     powerlinefreq: int
#     runs_amount: int
#     task: str
#     session: str

#     class Config:
#         schema_extra = {
#             "example": {
#                 "folder_name": "lab_study_1",
#                 "origin": "C:\\Users\\AD\\mne_data\\MNE-eegbci-data",
#                 "subjects": [1,2,5],
#                 "powerlinefreq": 50,
#                 "runs_amount": 14,
#                 "task": "MotorImagery",
#                 "session": "01"
#             }
#         }

@dataclass
class Eeg_MNE_Conversor:
    schema: Optional[BaseModel] 
    def __init__(self) -> None:
        self.schema = Conversor
    
    async def convert(self, folder_name: str,  origin: str , subjects: str, powerlinefreq: int, runs_amount: int, task: str, session: str = '01'):
            """BIDS conversion for group studies
            
            Here, we show how to do BIDS conversion for group studies.
            We will use the
            `EEG Motor Movement/Imagery Dataset <https://doi.org/10.13026/C28G6P>`_
            available on the PhysioBank database.
            We recommend that you go through the more basic BIDS conversion example before
            checking out this group conversion example: :ref:`ex-convert-mne-sample`
            

            Args:
                folder_name (str): Name of the destination folder, where will be the BIDS dataset. This folder will be created at the origin path.
                origin (str): Path to the folder containing the raw data.
                subjects (str): A string, with the number of each subject to convert, separated by comma.
                powerlinefreq (int): PowerLineFreq
                runs_amount (int): Amount of runs the dataset have.
            """

            # Authors: Mainak Jas <mainak.jas@telecom-paristech.fr>
            #          Teon Brooks <teon.brooks@gmail.com>
            #          Stefan Appelhoff <stefan.appelhoff@mailbox.org>
            #
            # License: BSD-3-Clause
            # Modified by José Carlos Mendoza Sosa

            # Fetch the data for several subjects and runs of a single task.
            # subject_ids = list(map(lambda x: int(x), subjects.split(',') )) 
            subject_ids = subjects

            # The run numbers in the eegbci are not consecutive ... we follow the online
            # documentation to get the 1st, 2nd, and 3rd run of one of the the motor
            # imagery task
            print(runs_amount)
            print(type(runs_amount))

            print(folder_name)
            print(powerlinefreq)
            runs = list(range(1,int(runs_amount)+1))
            # map the eegbci run numbers to the number of the run in the motor imagery task
            run_map = dict(zip(runs, range(1, int(runs_amount)+1)))

            for subject_id in subject_ids:
                eegbci.load_data(subject=subject_id, runs=runs, update_path=True)

            # get path to MNE directory with the downloaded example data
            # mne_data_dir = mne.get_config('MNE_DATASETS_EEGBCI_PATH')
            data_dir = origin

            # Make a path where we can save the data to
            bids_root = op.join(data_dir, folder_name)

            # To ensure the output path doesn't contain any leftover files from previous
            # tests and example runs, we simply delete it.
            # .. warning:: Do not delete directories that may contain important data!
            if op.exists(bids_root):
                shutil.rmtree(bids_root)

            # Get a list of the raw objects for this dataset to use their dates
            # to determine the number of daysback to use to anonymize.
            # While we're looping through the files, also generate the
            # BIDS-compatible names that will be used to save the files in BIDS.
            raw_list = list()
            bids_list = list()
            for subject_id in subject_ids:
                for run in runs:
                    raw_fname = eegbci.load_data(subject=subject_id, runs=run)[0]
                    raw = mne.io.read_raw_edf(raw_fname)
                    raw.info['line_freq'] = int(powerlinefreq)  # specify power line frequency
                    raw_list.append(raw)
                    bids_path = BIDSPath(subject=f'{subject_id:03}',
                                        session=session, task=task,
                                        run=f'{run_map[run]:02}',
                                        root=bids_root)
                    bids_list.append(bids_path)

            daysback_min, daysback_max = get_anonymization_daysback(raw_list)

            for raw, bids_path in zip(raw_list, bids_list):
                # By using the same anonymization `daysback` number we can
                # preserve the longitudinal structure of multiple sessions for a
                # single subject and the relation between subjects. Be sure to
                # change or delete this number before putting code online, you
                # wouldn't want to inadvertently de-anonymize your data.
                #
                # Note that we do not need to pass any events, as the dataset is already
                # equipped with annotations, which will be converted to BIDS events
                # automatically.
                write_raw_bids(raw, bids_path,
                            anonymize=dict(daysback=daysback_min + 2117),
                            overwrite=True)

            # Now let's see the structure of the BIDS folder we created.
            print_dir_tree(bids_root)

            # Now let's get an overview of the events on the whole dataset
            counts = count_events(bids_root)
            counts
            
            # Now let's generate a report on the dataset.
            dataset_report = make_report(root=bids_root)
            print(dataset_report)
    def get_schema(self):
        return self.schema
            
def initialize() -> None:
    factory.register("eeg_mne", Eeg_MNE_Conversor)  # type: ignore