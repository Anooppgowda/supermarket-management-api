from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.crud.sales import (
    create_sale,
    get_low_stock_products,
    get_sale,
    get_sales,
)
from app.database import get_db
from app.schemas.sale import SaleCreate, SaleResponse

router = APIRouter(
    prefix="/sales",
    tags=["Sales"],
)


@router.post("/", response_model=SaleResponse)
def create_new_sale(
    sale_data: SaleCreate,
    db: Session = Depends(get_db),
):
    return create_sale(db, sale_data)


@router.get("/", response_model=list[SaleResponse])
def read_sales(
    db: Session = Depends(get_db),
):
    return get_sales(db)


@router.get("/low-stock")
def read_low_stock_products(
    threshold: int = 10,
    db: Session = Depends(get_db),
):
    return get_low_stock_products(db, threshold)


@router.get("/{sale_id}", response_model=SaleResponse)
def read_sale(
    sale_id: int,
    db: Session = Depends(get_db),
):
    return get_sale(db, sale_id)