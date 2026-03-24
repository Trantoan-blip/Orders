from fastapi import FastAPI
from app.database import Base, engine
from app.routers import users, products, orders

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Order Management API")

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)

@app.get("/")
def root():
    return {"message": "Order Management API is running"}