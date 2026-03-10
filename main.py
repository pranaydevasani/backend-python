from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Simple Backend API", version="1.0.0")

class Item(BaseModel):
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: float

items_db = [
    Item(id=1, name="Laptop", description="A powerful laptop", price=999.99),
    Item(id=2, name="Mouse", description="Wireless mouse", price=29.99),
    Item(id=3, name="Keyboard", description="Mechanical keyboard", price=79.99)
]

@app.get("/")
def read_root():
    return {"message": "Welcome to Simple Backend API"}

@app.get("/items", response_model=List[Item])
def get_items():
    return items_db

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = next((item for item in items_db if item.id == item_id), None)
    if not item:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.post("/items", response_model=Item)
def create_item(item: Item):
    item.id = max([i.id for i in items_db]) + 1 if items_db else 1
    items_db.append(item)
    return item

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: Item):
    index = next((i for i, existing_item in enumerate(items_db) if existing_item.id == item_id), None)
    if index is None:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Item not found")
    item.id = item_id
    items_db[index] = item
    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    index = next((i for i, existing_item in enumerate(items_db) if existing_item.id == item_id), None)
    if index is None:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Item not found")
    items_db.pop(index)
    return {"message": "Item deleted successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
