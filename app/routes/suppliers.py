from fastapi import APIRouter, HTTPException, Depends, status
from app.models import *
from app.schemas import *
from app.utils.jwt_handler import *
from app.database import *



router = APIRouter()


@router.post("/suppliers", response_model=SupplierOut)
def add_suppliers(supplier:SupplierBase, db:Session = Depends(get_db), user:User = Depends(get_current_user)):
    new_supplier = Supplier(**supplier.dict())
    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)
    return new_supplier


@router.get("/supplier", response_model=list[SupplierOut])
def get_supplier(db:Session = Depends(get_db), user:User = Depends(get_current_user)):
    new_supplier = db.query(Supplier).all()
    return new_supplier


