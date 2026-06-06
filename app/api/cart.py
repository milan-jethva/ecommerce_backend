from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.cart import CartItemCreate, CartItemUpdate, CartResponse
from app.crud.cart import (
    get_or_create_cart, add_item_to_cart, update_cart_item,
    remove_cart_item, clear_cart, get_cart_item_by_id
)
from app.crud.product import get_product_by_id
from app.core.dependencies import get_current_active_user

router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("/", response_model=CartResponse)
def get_cart(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    cart = get_or_create_cart(db, current_user.id)
    return cart


@router.post("/", response_model=CartResponse)
def add_to_cart(
    data: CartItemCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    # check product exists
    product = get_product_by_id(db, data.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # check product is available
    if not product.is_available:
        raise HTTPException(status_code=400, detail="Product is not available")

    # check stock
    if product.stock < data.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")

    cart = get_or_create_cart(db, current_user.id)
    add_item_to_cart(db, cart.id, data)
    
    # refresh cart to get updated items
    db.refresh(cart)
    return cart


@router.put("/{item_id}", response_model=CartResponse)
def update_item(
    item_id: int,
    data: CartItemUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    # check item exists
    item = get_cart_item_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    # check quantity is valid
    if data.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be at least 1")

    update_cart_item(db, item_id, data)
    cart = get_or_create_cart(db, current_user.id)
    db.refresh(cart)
    return cart


@router.delete("/{item_id}", response_model=CartResponse)
def remove_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    item = get_cart_item_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    remove_cart_item(db, item_id)
    cart = get_or_create_cart(db, current_user.id)
    db.refresh(cart)
    return cart


@router.delete("/", status_code=204)
def clear_my_cart(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    cart = get_or_create_cart(db, current_user.id)
    clear_cart(db, cart.id)