from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import database, models, schemas
from app.utils.jwt_handler import *

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=schemas.ProductOut)
def add_product(product: schemas.ProductBase, db: Session = Depends(database.get_db), user: models.User = Depends(get_current_user)):
    new_product = models.Product(**product.dict())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.get("/", response_model=list[schemas.ProductOut])
def list_products(db: Session = Depends(database.get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.Product).all()

@router.get("/low-stock", response_model=list[schemas.ProductOut])
def get_low_stock(db: Session = Depends(database.get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.Product).filter(models.Product.stock <= models.Product.min_stock).all()
