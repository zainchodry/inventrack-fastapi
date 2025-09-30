from pydantic import BaseModel, EmailStr
from typing import Optional




class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str




class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr

    class Config:
        from_attributes = True




class Token(BaseModel):
    access_token:str
    token_type:str


class SupplierBase(BaseModel):
    name: str
    contact: str

class SupplierOut(SupplierBase):
    id: int
    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    name: str
    stock: int
    price: float
    min_stock: int
    supplier_id: int

class ProductOut(ProductBase):
    id: int
    supplier: SupplierOut
    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    product_id: int
    quantity: int

class OrderOut(OrderBase):
    id: int
    class Config:
        from_attributes = True
