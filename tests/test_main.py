def test_read_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI!"}


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_item(client):
    payload = {"name": "Laptop", "price": 999.99, "description": "Gaming laptop"}
    response = client.post("/items", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Laptop"
    assert data["price"] == 999.99
    assert data["description"] == "Gaming laptop"


def test_create_item_validation_error(client):
    response = client.post("/items", json={"name": "", "price": -10})
    assert response.status_code == 422


def test_get_item(client):
    created = client.post(
        "/items",
        json={"name": "Mouse", "price": 29.99},
    ).json()

    response = client.get(f"/items/{created['id']}")
    assert response.status_code == 200
    assert response.json()["name"] == "Mouse"


def test_get_item_not_found(client):
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}


def test_list_items(client):
    client.post("/items", json={"name": "Keyboard", "price": 79.0})
    client.post("/items", json={"name": "Monitor", "price": 299.0})

    response = client.get("/items")
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 2
    assert items[0]["name"] == "Keyboard"
    assert items[1]["name"] == "Monitor"


def test_list_items_empty(client):
    response = client.get("/items")
    assert response.status_code == 200
    assert response.json() == []
