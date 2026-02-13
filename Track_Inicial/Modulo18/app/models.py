from pydantic import BaseModel
from typing import Optional


class OrderCreate(BaseModel):
    customer_name: str
    item: str
    quantity: int

class Order(OrderCreate):
    id: int