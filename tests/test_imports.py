"""Smoke tests for the locked scientific stack."""

import bosch_etch


def test_project_version() -> None:
    assert bosch_etch.__version__ == "0.1.0"


def test_scientific_imports() -> None:
    import matplotlib
    import netCDF4
    import numpy
    import openpyxl
    import pandas
    import scipy
    import sklearn
    import torch
    import tqdm
    import yaml

    for module in (
        matplotlib,
        netCDF4,
        numpy,
        openpyxl,
        pandas,
        scipy,
        sklearn,
        torch,
        tqdm,
        yaml,
    ):
        assert module is not None
