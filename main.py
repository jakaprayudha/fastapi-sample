from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# =========================
# 📦 Model (Schema)
# =========================
class Product(BaseModel):
    name: str
    price: float
    stock: int

class ProductResponse(Product):
    id: int

# =========================
# 🗄️ Fake Database (In-Memory)
# =========================
products: List[ProductResponse] = []
current_id = 1

# =========================
# ➕ CREATE Product
# =========================
@app.post("/products", response_model=ProductResponse)
async def create_product(product: Product):
    global current_id

    new_product = ProductResponse(id=current_id, **product.dict())
    products.append(new_product)

    current_id += 1
    return new_product

# =========================
# GET All Products
# =========================
@app.get("/products", response_model=List[ProductResponse])
async def get_products():
    return products

# =========================
# GET Product by ID
# =========================
@app.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

# =========================
# UPDATE Product
# =========================
@app.put("/products/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, updated_product: Product):
    for index, product in enumerate(products):
        if product.id == product_id:
            updated = ProductResponse(id=product_id, **updated_product.dict())
            products[index] = updated
            return updated

    raise HTTPException(status_code=404, detail="Product not found")

# =========================
# DELETE Product
# =========================
@app.delete("/products/{product_id}")
async def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product.id == product_id:
            deleted = products.pop(index)
            return {"message": "Product deleted", "data": deleted}

    raise HTTPException(status_code=404, detail="Product not found")