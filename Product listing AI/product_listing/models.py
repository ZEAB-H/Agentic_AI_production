from typing import List

from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str = Field(description="The name of the product.")
    price: float = Field(description="The product's price.")
    features: List[str] = Field(description="Product's features.")
    category: str = Field(
        description="Product category. One of [Beverages, Dairy, Grocery]"
    )
