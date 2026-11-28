from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Simple FastAPI App", version="1.0.0")


class Item(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    price: float = Field(..., gt=0)
    description: str | None = None


class ItemResponse(Item):
    id: int


items_db: dict[int, ItemResponse] = {}
_next_id = 1


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    item = items_db.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: Item):
    global _next_id
    response = ItemResponse(id=_next_id, **item.model_dump())
    items_db[_next_id] = response
    _next_id += 1
    return response


@app.get("/items", response_model=list[ItemResponse])
def list_items():
    return list(items_db.values())
