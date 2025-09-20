from fastapi.testclient import TestClient
from app.main import app

# Crea un cliente de prueba
client = TestClient(app)

def test_create_item():
    response = client.post("/items/", json={"name": "test_item", "price": 10.99})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "test_item"
    assert "id" in data

def test_read_items():
    response = client.get("/items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_read_single_item():
    # Primero, crea un item para la prueba de lectura
    create_response = client.post("/items/", json={"name": "read_item", "price": 5.00})
    item_id = create_response.json()["id"]
    
    # Ahora, prueba el endpoint de lectura
    read_response = client.get(f"/items/{item_id}")
    assert read_response.status_code == 200
    assert read_response.json()["name"] == "read_item"

def test_read_item_not_found():
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"

def test_update_item():
    # Primero, crea un item para la prueba de actualización
    create_response = client.post("/items/", json={"name": "old_name", "price": 20.00})
    item_id = create_response.json()["id"]

    # Ahora, actualiza el item
    update_response = client.put(f"/items/{item_id}", json={"name": "new_name", "price": 25.00})
    assert update_response.status_code == 200
    assert update_response.json()["name"] == "new_name"

def test_delete_item():
    # Primero, crea un item para la prueba de eliminación
    create_response = client.post("/items/", json={"name": "delete_me", "price": 1.00})
    item_id = create_response.json()["id"]

    # Ahora, elimina el item
    delete_response = client.delete(f"/items/{item_id}")
    assert delete_response.status_code == 204

    # Verifica que el item ya no existe
    get_response = client.get(f"/items/{item_id}")
    assert get_response.status_code == 404