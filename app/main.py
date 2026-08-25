from fastapi import FastAPI

from app.database import Base, engine
from app.models import (
    Category,
    Product,
    Customer,
    Supplier,
    Sale,
    SaleItem,
)

from app.routers.category import router as category_router
from app.routers.product import router as product_router
from app.routers.customers import router as customers_router
from app.routers.suppliers import router as suppliers_router
from app.routers.sales import router as sales_router
from app.routers.reports import router as reports_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Supermarket Management API",
    description="Supermarket Product, Category, Customer, Supplier, Sales and Billing Management API",
    version="1.0.0",
)


app.include_router(category_router)
app.include_router(product_router)
app.include_router(customers_router)
app.include_router(suppliers_router)
app.include_router(sales_router)
app.include_router(reports_router)


@app.get("/")
def root():
    return {
        "message": "Supermarket API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }