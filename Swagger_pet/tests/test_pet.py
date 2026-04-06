import pytest

from api.add_pet_api import add_pet

def test_case():
    response = add_pet()
    print(response)
    