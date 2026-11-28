import pytest
from fastapi.testclient import TestClient

import app.main as main_module
from app.main import app, items_db


@pytest.fixture
def client():
    items_db.clear()
    main_module._next_id = 1

    with TestClient(app) as test_client:
        yield test_client

    items_db.clear()
    main_module._next_id = 1
