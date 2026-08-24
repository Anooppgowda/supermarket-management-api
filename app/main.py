from fastapi import FastAPI
from app.database import init_db
from app.routers.customers import router as customers_router
from app.routers.suppliers import router as suppliers_router

app = FastAPI(
    title="Supermarket Management API",
    description="API for managing supermarket products, customers, suppliers, sales and reports",
    version="1.0.0"
)
app.include_router(customers_router)
app.include_router(suppliers_router)

@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def root():
    return {
        "message": "Supermarket Management API is running"
    }