from __future__ import absolute_import, division, print_function

from setuptools import find_packages,setup

setup(
    name='convobids',
    version='1.0.0',
    author='soyjosec',
    author_email="ckmendoza3198@gmail.com",
    packages=find_packages('convobids'),
    
    install_requires=['fastapi', 'uvicorn'],
    
    entrypoints={
        'console_scripts':[
            'convobids=convobids.convobids.main:main'    
        ],
    }
)