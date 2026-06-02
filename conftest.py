import pytest
import yaml
from core.api_client import APIClient
from core.yaml_loader import load_all_yaml_cases
from core.variables import VariableManager
import logging
import sys
from datetime import datetime
import os

def pytest_addoption(parser):
    parser.addoption("--env",default="test",choices=["dev","test","prod"])

@pytest.fixture(scope="session")
def config(request):
    env=request.config.getoption("--env")
    with open(f"config/{env}.yaml","r",encoding="utf-8") as f:
        return yaml.safe_load(f)

@pytest.fixture(scope="session")
def api_client(config):
    return APIClient(config["base_url"],config.get("timeout",30))

@pytest.fixture(scope="function")
def var_manager():
    return VariableManager()

def pytest_generate_tests(metafunc):
    if 'case' in metafunc.fixturenames:
        all_cases=load_all_yaml_cases("testcases")
        metafunc.parametrize("case",all_cases,ids=[case.get("name",'unnamed') for case in all_cases])

    