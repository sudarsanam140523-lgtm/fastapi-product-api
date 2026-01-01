from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    price: float
    inventory: int
    description: str | None = None

class ProductCreate(ProductBase):
    pass
    description: str | None = None

class Product(ProductBase):
    id: int
    description: str | None = None

    class Config:
        from_attributes = True # This allows Pydantic to read data from ORM models