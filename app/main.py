from fastapi import FastAPI

from app.database import Base, engine
from app.models import Category, Product
from app.routers.category import router as category_router
from app.routers.product import router as product_router
from app.routers.sales import router as sales_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Supermarket Management API",
    description="Supermarket Product, Category, Sales and Billing Management API",
    version="1.0.0",
)


app.include_router(category_router)
app.include_router(product_router)
app.include_router(sales_router)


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