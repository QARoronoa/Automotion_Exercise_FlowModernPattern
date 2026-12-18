import pytest

from faker import Faker

faker = Faker(locale='fr_FR')

@pytest.fixture
def new_user():
    return {
        "firstname" : faker.first_name(),
        "lastname" : faker.last_name(),
        "email" : faker.email(),
        "password" : faker.password()
    }