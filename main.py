from fastapi import FastAPI
app = FastAPI()
#sample products data
products = [
    {"name":"Wireless Mouse","price":499,"category":"electronics"},
    {"name":"USB Hub","price":799,"category":"electronics"},
    {"name":"Keyboard","price":999,"category":"electronics"},
    {"name":"Notebook","price":100,"category":"stationary"}
]
@app.get("/")
def home():
    return {"message":"FastAPI Assignment Running"}
@app.get("/products/filter")
def filter_products(min_price: int = 0):
    result = []
    for product in products:
        if product["price"] >= min_price:
            result.append(product)
    return result
@app.get("/products/{product_id}/price")
def get_product_price(product_id:int):
    if product_id < 0 or product_id >=len(products):
        return {"error":"product not found"}
    product = products[product_id]
    return {
        "name":product["name"],
        "price":product["price"]
    }
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional
app = FastAPI()
feedback_list = []
class CustomerFeedback(BaseModel):
    customer_name: str = Field(...,min_length=2)
    product_id: int = Field(...,gt=0)
    rating: int = Field(...,ge=1, le=5)
    comment: Optional[str]=Field(None,max_length=300)
@app.post("/feedback")
def submit_feedback(feedback: CustomerFeedback):
    feedback_list.append(feedback)
    return {
        "message":"Feedback submitted successfully",
        "feedback":feedback,
        "total_feedback": len(feedback_list)
    }
@app.get("/products/summary")
def product_summary():
    products = [
        {"name":"USB Hub","price":799,"category":"Electronics","stock":2},
        {"name":"pen Set","price":49,"category":"Stationary","stock":5},
        {"name":"Mouse","price":299,"category":"Electronics","stock":1},
        {"name":"Notebook","price":99,"category":"Stationary","stock":0}
    ]
    total_products = len(products)
    in_stock_count = len([p for p in products if p["stock"] > 0])
    out_of_stock_count = len([p for p in products if p["stock"] == 0])
    most_expensive = max(products,key=lambda x: x["price"])
    cheapest = min(products, key=lambda x:x["price"])
    categories = list(set([p["category"] for p in products]))

    return {
    "Total_products":total_products,
    "in_stock_count":in_stock_count,
    "Out_of_stock_count":out_of_stock_count,
    "most_expensive": {
        "name": most_expensive["name"],
        "price": most_expensive["price"]
    },
    "cheapest": {
        "name": cheapest["name"],
        "price": cheapest["price"]
    },
    "categories":categories

    }
@app.get("/order/process")
def process_order():
    return {
        "Company":"TechCorp",
        "Confirmed":[
            {
            "products":"Wireless Mouse",
            "qty":3,
            "subtotal":1497
            }

        ],
        "failed":[
            {
                "product_id":3,
                "reason":"USB Hub is out of stock"
            }
        ],
        "grand_total":1497
    }