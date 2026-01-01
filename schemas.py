from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    price: float
    inventory: int

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True # This allows Pydantic to read data from ORM models