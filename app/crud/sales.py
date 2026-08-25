from decimal import Decimal

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.product import Product
from app.models.sale import Sale
from app.models.sale_item import SaleItem
from app.schemas.sale import SaleCreate


def create_sale(db: Session, sale_data: SaleCreate):
    # 1. Check whether the customer exists
    customer = (
        db.query(Customer)
        .filter(Customer.id == sale_data.customer_id)
        .first()
    )

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found",
        )

    # Make sure the bill contains at least one product
    if not sale_data.items:
        raise HTTPException(
            status_code=400,
            detail="Sale must contain at least one product",
        )

    total_amount = Decimal("0.00")
    sale_items = []

    # 2. Check products and stock
    for item in sale_data.items:

        product = (
            db.query(Product)
            .filter(Product.id == item.product_id)
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=404,
                detail=f"Product {item.product_id} not found",
            )

        # 3. Check available stock
        if product.stock < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Insufficient stock for {product.name}. "
                    f"Available stock: {product.stock}"
                ),
            )

        # 4. Calculate subtotal
        unit_price = Decimal(str(product.price))
        subtotal = unit_price * item.quantity

        total_amount += subtotal

        # 5. Reduce product stock
        product.stock -= item.quantity

        # 6. Prepare sale item
        sale_item = SaleItem(
            product_id=product.id,
            quantity=item.quantity,
            unit_price=unit_price,
            subtotal=subtotal,
        )

        sale_items.append(sale_item)

    # 7. Create the sale/bill
    sale = Sale(
        customer_id=sale_data.customer_id,
        total_amount=total_amount,
    )

    db.add(sale)
    db.flush()

    # 8. Connect sale items to the sale
    for sale_item in sale_items:
        sale_item.sale_id = sale.id
        db.add(sale_item)

    # 9. Save everything
    db.commit()

    # 10. Refresh the sale object
    db.refresh(sale)

    return sale


def get_sales(db: Session):
    return db.query(Sale).all()


def get_sale(db: Session, sale_id: int):
    sale = (
        db.query(Sale)
        .filter(Sale.id == sale_id)
        .first()
    )

    if not sale:
        raise HTTPException(
            status_code=404,
            detail="Sale not found",
        )

    return sale


def get_low_stock_products(
    db: Session,
    threshold: int = 10,
):
    return (
        db.query(Product)
        .filter(Product.stock <= threshold)
        .all()
    )