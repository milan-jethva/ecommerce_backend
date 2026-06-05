from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.product import (
    ProductCreate, ProductResponse, ProductUpdate,
    CategoryCreate, CategoryResponse
)
from app.crud.product import (
    create_category, get_all_categories, get_category_by_id,
    get_category_by_name, create_product, get_all_products,
    get_product_by_id, update_product, delete_product
)
from app.core.dependencies import get_current_active_user, get_admin_user

router = APIRouter(tags=["Products"])

# --- Category routes ---

@router.post("/categories", response_model=CategoryResponse, status_code=201)
def create_new_category(
    data: CategoryCreate,
    db: Session = Depends(get_db),
    admin = Depends(get_admin_user)
):
    existing = get_category_by_name(db, data.name)
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Category already exists"
        )
    return create_category(db, data)


@router.get("/categories", response_model=List[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return get_all_categories(db)


@router.get("/categories/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = get_category_by_id(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


# --- Product routes ---

@router.get("/products", response_model=List[ProductResponse])
def get_products(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return get_all_products(db, skip=skip, limit=limit)


@router.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/products", response_model=ProductResponse, status_code=201)
def create_new_product(
    data: ProductCreate,
    db: Session = Depends(get_db),
    admin = Depends(get_admin_user)
):
    if data.category_id:
        category = get_category_by_id(db, data.category_id)
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
    return create_product(db, data)


@router.put("/products/{product_id}", response_model=ProductResponse)
def update_existing_product(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db),
    admin = Depends(get_admin_user)
):
    product = update_product(db, product_id, data)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.delete("/products/{product_id}", status_code=204)
def delete_existing_product(
    product_id: int,
    db: Session = Depends(get_db),
    admin = Depends(get_admin_user)
):
    product = delete_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")