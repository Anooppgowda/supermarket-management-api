from datetime import date, datetime, time

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.product import Product
from app.models.sale import Sale
from app.models.sale_item import SaleItem

router = APIRouter(
    prefix="/reports",
    tags=["Reports"],
)


@router.get("/daily-sales")
def daily_sales_report(
    report_date: date = Query(..., description="Date for the sales report"),
    db: Session = Depends(get_db),
):
    start_datetime = datetime.combine(report_date, time.min)
    end_datetime = datetime.combine(report_date, time.max)

    result = (
        db.query(
            func.count(Sale.id).label("total_bills"),
            func.coalesce(func.sum(Sale.total_amount), 0).label(
                "total_sales"
            ),
        )
        .filter(
            Sale.created_at >= start_datetime,
            Sale.created_at <= end_datetime,
        )
        .first()
    )

    return {
        "date": report_date,
        "total_bills": result.total_bills or 0,
        "total_sales": result.total_sales or 0,
    }


@router.get("/revenue")
def total_revenue_report(
    start_date: date | None = Query(
        None,
        description="Start date",
    ),
    end_date: date | None = Query(
        None,
        description="End date",
    ),
    db: Session = Depends(get_db),
):
    query = db.query(
        func.coalesce(func.sum(Sale.total_amount), 0).label(
            "total_revenue"
        )
    )

    if start_date:
        start_datetime = datetime.combine(start_date, time.min)
        query = query.filter(Sale.created_at >= start_datetime)

    if end_date:
        end_datetime = datetime.combine(end_date, time.max)
        query = query.filter(Sale.created_at <= end_datetime)

    result = query.first()

    return {
        "start_date": start_date,
        "end_date": end_date,
        "total_revenue": result.total_revenue or 0,
    }


@router.get("/product-sales")
def product_sales_summary(
    db: Session = Depends(get_db),
):
    results = (
        db.query(
            Product.id.label("product_id"),
            Product.name.label("product_name"),
            func.coalesce(func.sum(SaleItem.quantity), 0).label(
                "quantity_sold"
            ),
            func.coalesce(func.sum(SaleItem.subtotal), 0).label(
                "total_sales"
            ),
        )
        .join(
            SaleItem,
            SaleItem.product_id == Product.id,
        )
        .group_by(
            Product.id,
            Product.name,
        )
        .order_by(
            func.sum(SaleItem.quantity).desc()
        )
        .all()
    )

    return [
        {
            "product_id": row.product_id,
            "product_name": row.product_name,
            "quantity_sold": row.quantity_sold,
            "total_sales": row.total_sales,
        }
        for row in results
    ]