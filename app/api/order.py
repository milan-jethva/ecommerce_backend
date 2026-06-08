from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.order import OrderResponse, OrderStatusUpdate
from app.crud.order import (
    create_order_from_cart, get_user_orders,
    get_order_by_id, cancel_order, update_order_status
)
from app.crud.cart import get_or_create_cart, clear_cart
from app.core.dependencies import get_current_active_user, get_admin_user
from app.models.order import OrderStatus

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse, status_code=201)
def place_order(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    # get user cart
    cart = get_or_create_cart(db, current_user.id)

    # check cart has items
    active_items = [i for i in cart.items if not i.is_deleted]
    if not active_items:
        raise HTTPException(
            status_code=400,
            detail="Your cart is empty"
        )

    # check all products have enough stock
    for item in active_items:
        if item.product.stock < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Not enough stock for {item.product.name}"
            )

    # create order from cart
    order = create_order_from_cart(db, current_user.id, cart)
    if not order:
        raise HTTPException(
            status_code=400,
            detail="Could not create order"
        )

    # clear the cart after order placed
    clear_cart(db, cart.id)

    return order


@router.get("/", response_model=List[OrderResponse])
def get_my_orders(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    return get_user_orders(db, current_user.id)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    order = get_order_by_id(db, order_id)

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    # user can only see their own orders
    if order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your order")

    return order


@router.put("/{order_id}/cancel", response_model=OrderResponse)
def cancel_my_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    order = get_order_by_id(db, order_id)

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    # user can only cancel their own orders
    if order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your order")

    # can only cancel pending orders
    if order.status != OrderStatus.pending:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot cancel order with status {order.status}"
        )

    return cancel_order(db, order_id)


# admin only
@router.put("/{order_id}/status", response_model=OrderResponse)
def change_order_status(
    order_id: int,
    data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    admin = Depends(get_admin_user)
):
    order = update_order_status(db, order_id, data.status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order