from fastapi import APIRouter, Depends, HTTPException, status
from app.models import *
from app.schemas import *
from app.database import *
from app.utils.jwt_handler import *



router = APIRouter()

@router.post("/orders", response_model=OrderOut)
def create_order(order:OrderBase, db:Session = Depends(get_db), user:User = Depends(get_current_user)):
    product = db.query(Product).filter(Product.id == order.product_id).first()
    if not product:
        return {"error":"Product Not Found"}
    
    product.stock -= order.quantity
    new_order = Order(**order.dict())
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order



@router.get("/orders", response_model = list[OrderBase])
def get_order(db:Session = Depends(get_db), user:User = Depends(get_current_user)):
    new_order = db.query(Order).all()
    return new_order


