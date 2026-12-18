from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    title: str = Field(max_length=100)
    brand: str = Field(max_length=50)
    description: str | None = None
    price: float = Field(gt=0)
    in_stock: bool = True

class ProductUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=100)
    brand: str | None = Field(default=None, max_length=50)
    description: str | None = None
    price: float | None = Field(default=None, gt=0)
    in_stock: bool | None = None

class ProductRead(BaseModel):
    id: int
    title: str
    brand: str
    description: str | None
    price: float
    in_stock: bool

    model_config = {"from_attributes": True}
