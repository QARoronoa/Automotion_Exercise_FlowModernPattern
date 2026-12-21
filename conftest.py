import pytest
import json
from faker import Faker
from pathlib import Path

faker = Faker(locale='fr_FR')

@pytest.fixture
def new_user():
    return {
        "firstname" : faker.first_name(),
        "lastname" : faker.last_name(),
        "email" : faker.email(),
        "password" : faker.password()
    }

@pytest.fixture(scope="session")
def fill_credential():
    chemin = Path(__file__).parent/"core"/"data"/"credentials.json"
    with open(chemin, "r") as file:
        credentials = json.load(file)
        return credentials