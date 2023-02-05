from setuptools import setup, find_namespace_packages, find_packages


setup(
    name='convobids',
    author='soyjosec',
    version='1.0.0',
    packages=find_packages('convobids'),
    # package_dir={"": "src"},
    install_requires =[
        'fastapi',
        'uvicorn'
    ],
    entry_points={
        'console_scripts': [
            'convobids = src.convobids.app:main',
            'ped = src.convobids.ped:run'
        ]
    }
)