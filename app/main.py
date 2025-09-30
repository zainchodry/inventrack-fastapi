from fastapi import FastAPI
from app.database import Base, engine
from app.routes import users, inventory, orders, suppliers

app = FastAPI()


Base.metadata.create_all(engine)


app.include_router(users.router)
app.include_router(inventory.router)
app.include_router(orders.router)
app.include_router(suppliers.router)




