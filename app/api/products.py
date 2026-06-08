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
from app.services.cache_service import (
    get_cached, set_cache, clear_products_cache,
    clear_categories_cache, PRODUCTS_CACHE_KEY, CATEGORIES_CACHE_KEY
)
from app.schemas.product import ProductResponse, CategoryResponse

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
        raise HTTPException(status_code=400, detail="Category already exists")
    category = create_category(db, data)

    # clear cache so next GET gets fresh data
    clear_categories_cache()

    return category


@router.get("/categories", response_model=List[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):

    # check cache first
    cached = get_cached(CATEGORIES_CACHE_KEY)
    if cached:
        return cached

    # cache miss — get from DB
    categories = get_all_categories(db)

    # save to cache
    data = [CategoryResponse.model_validate(c).model_dump() for c in categories]
    set_cache(CATEGORIES_CACHE_KEY, data)

    return categories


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
    # only cache first page
    if skip == 0 and limit == 10:
        cached = get_cached(PRODUCTS_CACHE_KEY)
        if cached:
            return cached

    # cache miss — get from DB
    products = get_all_products(db, skip=skip, limit=limit)

    # save first page to cache
    if skip == 0 and limit == 10:
        data = [ProductResponse.model_validate(p).model_dump(mode="json") for p in products]
        set_cache(PRODUCTS_CACHE_KEY, data)

    return products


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

    product = create_product(db, data)

    # clear cache — product list changed
    clear_products_cache()

    return product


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

    # clear cache — product data changed
    clear_products_cache()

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

    # clear cache — product deleted
    clear_products_cache()