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
from fastapi import APIRouter


from mne_bids import (write_raw_bids, BIDSPath,
                    get_anonymization_daysback, make_report,
                    print_dir_tree)
from mne_bids.stats import count_events
from pyparsing import original_text_for


eeg_mne = APIRouter()



@eeg_mne.post("/convert-subject")
def convert_subject(subject: str, run: int, powerlinefreq: int):


    # Download the data for subject 1, for the 2 minutes of eyes closed rest task.
    # From the online documentation of the data we know that run "2" corresponds
    # to the "eyes closed" task.
    _subject = int(subject)
    _run = run
    eegbci.load_data(subject=_subject, runs=_run, update_path=True)

    # get MNE directory with example data
    mne_data_dir = mne.get_config('MNE_DATASETS_EEGBCI_PATH')
    print(mne_data_dir)
    data_dir = op.join(mne_data_dir, 'MNE-eegbci-data')
    
    # Load the data from "2 minutes eyes closed rest"
    edf_path = eegbci.load_data(subject=_subject, runs=_run)[0]
    raw = mne.io.read_raw_edf(edf_path, preload=False)
    raw.info['line_freq'] = powerlinefreq  # specify power line frequency as required by BIDS
    subject_id = subject

    # define a task name and a directory where to save the data to
    task = 'RestEyesClosed'
    bids_root = op.join(mne_data_dir, 'eegmmidb_bids_eeg_example')
    # if op.exists(bids_root):
    #     shutil.rmtree(bids_root)
    print(raw.annotations)
    bids_path = BIDSPath(subject=subject_id, task=task, root=bids_root)
    write_raw_bids(raw, bids_path, overwrite=True)
    print_dir_tree(bids_root)
     
async def convert_group_studies(folder_name: str,  origin: str , subjects: str, powerlinefreq: int, runs_amount: int):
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
        subjects (str): Lista de sujetos que se van  a convertir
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
    subject_ids = list(map(lambda x: int(x), subjects.split(',') )) 

    # The run numbers in the eegbci are not consecutive ... we follow the online
    # documentation to get the 1st, 2nd, and 3rd run of one of the the motor
    # imagery task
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
                                session='01', task='MotorImagery',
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
    """
    BIDS conversion for group studies
    
    Here, we show how to do BIDS conversion for group studies.
    We will use the
    `EEG Motor Movement/Imagery Dataset <https://doi.org/10.13026/C28G6P>`_
    available on the PhysioBank database.
    We recommend that you go through the more basic BIDS conversion example before
    checking out this group conversion example: :ref:`ex-convert-mne-sample`
    """

    subject_ids = list(map(lambda x: int(x), subjects.split(',') )) 

    # The run numbers in the eegbci are not consecutive 
    runs = [
        4,   # This is run #1 of imagining to open/close left or right fist
        8,   # ... run #2
        13,  # ... run #3
    
    ]
    
    # map the eegbci run numbers to the number of the run in the motor imagery task
    run_map = dict(zip(runs, range(1, 4)))

    for subject_id in subject_ids:
        eegbci.load_data(subject=subject_id, runs=runs, update_path=True)

    # get path to MNE directory with the downloaded example data
    # mne_data_dir = mne.get_config('MNE_DATASETS_EEGBCI_PATH')
    data_dir = origin
    
    # Make a path where we can save the data to
    bids_root = op.join(data_dir, folder_name)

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
            raw.info['line_freq'] = powerlinefreq  # specify power line frequency
            raw_list.append(raw)
            bids_path = BIDSPath(subject=f'{subject_id:03}',
                                session='01', task='MotorImagery',
                                run=f'{run_map[run]:02}',
                                root=bids_root)
            bids_list.append(bids_path)

    daysback_min, daysback_max = get_anonymization_daysback(raw_list)

    for raw, bids_path in zip(raw_list, bids_list):
        write_raw_bids(raw, bids_path,
                    anonymize=dict(daysback=daysback_min + 2117),
                    overwrite=True)

    print_dir_tree(bids_root)
    counts = count_events(bids_root)
    dataset_report = make_report(root=bids_root)
    print(dataset_report)   
   