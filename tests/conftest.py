import pytest
from fastapi.testclient import TestClient

from app.db.init_db import init_database
from app.main import app


@pytest.fixture(scope="session", autouse=True)
def initialize_database():
    init_database()


@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client
