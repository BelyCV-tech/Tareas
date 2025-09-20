from fastapi import FastAPI, HTTPException, status
from typing import Dict, List
from .models import ItemInDB, ItemCreate

# Inicializa la aplicación FastAPI
app = FastAPI(
    title="API de Items Belycv",
    description="Una API REST simple con operaciones CRUD para gestionar items."
)

# "Base de datos" en memoria
items_db: Dict[int, dict] = {}
next_id = 1

# Operaciones CRUD

@app.post("/items/", response_model=ItemInDB, status_code=status.HTTP_201_CREATED, summary="Crear un nuevo item")
def create_item(item: ItemCreate):
    """
    Crea un nuevo item y lo almacena en la base de datos.
    """
    global next_id
    item_data = item.dict()
    item_data["id"] = next_id
    items_db[next_id] = item_data
    next_id += 1
    return item_data

@app.get("/items/", response_model=List[ItemInDB], summary="Leer todos los items")
def read_items():
    """
    Recupera todos los items de la base de datos.
    """
    return list(items_db.values())

@app.get("/items/{item_id}", response_model=ItemInDB, summary="Leer un solo item")
def read_item(item_id: int):
    """
    Recupera un solo item por su ID.
    Lanza un error 404 si el item no se encuentra.
    """
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]

@app.put("/items/{item_id}", response_model=ItemInDB, summary="Actualizar un item existente")
def update_item(item_id: int, item: ItemCreate):
    """
    Actualiza un item existente por su ID.
    Lanza un error 404 si el item no se encuentra.
    """
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id].update(item.dict())
    return items_db[item_id]

@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar un item")
def delete_item(item_id: int):
    """
    Elimina un item por su ID.
    Lanza un error 404 si el item no se encuentra.
    """
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return {"message": "Item deleted"}

