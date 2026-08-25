from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.supplier import (
    SupplierCreate,
    SupplierUpdate,
    SupplierResponse
)
from app.crud.suppliers import (
    create_supplier,
    get_suppliers,
    get_supplier,
    update_supplier,
    delete_supplier
)


router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"]
)


@router.post("/", response_model=SupplierResponse)
def create_supplier_api(
    supplier: SupplierCreate,
    db: Session = Depends(get_db)
):
    return create_supplier(db, supplier)


@router.get("/", response_model=list[SupplierResponse])
def get_suppliers_api(
    db: Session = Depends(get_db)
):
    return get_suppliers(db)


@router.get("/{supplier_id}", response_model=SupplierResponse)
def get_supplier_api(
    supplier_id: int,
    db: Session = Depends(get_db)
):
    supplier = get_supplier(db, supplier_id)

    if not supplier:
        raise HTTPException(
            status_code=404,
            detail="Supplier not found"
        )

    return supplier


@router.put("/{supplier_id}", response_model=SupplierResponse)
def update_supplier_api(
    supplier_id: int,
    supplier: SupplierUpdate,
    db: Session = Depends(get_db)
):
    updated_supplier = update_supplier(
        db,
        supplier_id,
        supplier
    )

    if not updated_supplier:
        raise HTTPException(
            status_code=404,
            detail="Supplier not found"
        )

    return updated_supplier


@router.delete("/{supplier_id}")
def delete_supplier_api(
    supplier_id: int,
    db: Session = Depends(get_db)
):
    deleted_supplier = delete_supplier(db, supplier_id)

    if not deleted_supplier:
        raise HTTPException(
            status_code=404,
            detail="Supplier not found"
        )

    return {
        "message": "Supplier deleted successfully"
    }