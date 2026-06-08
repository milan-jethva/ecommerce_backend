from sqlalchemy.orm import Session
from decimal import Decimal
from app.models.order import Order, OrderItem, OrderStatus
from app.models.cart import Cart, CartItem

def create_order_from_cart(db: Session, user_id: int, cart: Cart):
    # calculate total price from cart items
    total_price = Decimal(0)
    for item in cart.items:
        if not item.is_deleted:
            total_price += item.product.price * item.quantity

    # check cart is not empty
    if total_price == 0:
        return None

    # create the order
    order = Order(
        user_id=user_id,
        total_price=total_price,
        status=OrderStatus.pending
    )
    db.add(order)
    db.flush()  # get order.id without committing yet

    # create order items from cart items
    for item in cart.items:
        if not item.is_deleted:
            order_item = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=item.product.price
            )
            db.add(order_item)

            # reduce product stock
            item.product.stock -= item.quantity

    db.commit()
    db.refresh(order)
    return order


def get_user_orders(db: Session, user_id: int):
    return db.query(Order).filter(
        Order.user_id == user_id,
        Order.is_deleted == False
    ).all()


def get_order_by_id(db: Session, order_id: int):
    return db.query(Order).filter(
        Order.id == order_id,
        Order.is_deleted == False
    ).first()


def cancel_order(db: Session, order_id: int):
    order = get_order_by_id(db, order_id)
    if not order:
        return None

    # restore product stock
    for item in order.items:
        item.product.stock += item.quantity

    order.status = OrderStatus.cancelled
    db.commit()
    db.refresh(order)
    return order


def update_order_status(db: Session, order_id: int, status: OrderStatus):
    order = get_order_by_id(db, order_id)
    if not order:
        return None
    order.status = status
    db.commit()
    db.refresh(order)
    return order


def update_order_payment_reference(db: Session, order_id: int, reference: str):
    order = get_order_by_id(db, order_id)
    if not order:
        return None
    order.payment_reference = reference
    db.commit()
    db.refresh(order)
    return order