from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI()

sample_product_1 = {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99}
sample_product_2 = {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99}
sample_product_3 = {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99}
sample_product_4 = {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99}
sample_product_5 = {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99}

products = [sample_product_1, sample_product_2, sample_product_3, sample_product_4, sample_product_5]

@app.get("/product/{product_id}")
def get_product(product_id: int):
    for p in products:
        if p["product_id"] == product_id:
            return p
    return {"error": "Product not found"}

@app.get("/products/search")
def search_products(keyword: str, category: Optional[str] = None, limit: int = 10):
    result = []
    for p in products:
        if keyword.lower() in p["name"].lower():
            if category is None or p["category"].lower() == category.lower():
                result.append(p)
    return result[:limit]