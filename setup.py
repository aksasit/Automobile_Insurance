# This is a Python script for setting up the package using setuptools.
# For local packages, you can use the following command to install the package in editable mode: -e . 

from setuptools import setup, find_packages

setup(
    name="src",
    version="0.0.1",
    author="Asit Kumar Sahoo",
    author_email="sahooasit621@gmail.com",
    packages=find_packages()
)