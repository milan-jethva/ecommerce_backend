from sqlalchemy.orm import Session
from app.models.cart import Cart, CartItem
from app.schemas.cart import CartItemCreate, CartItemUpdate

def get_or_create_cart(db: Session, user_id: int):
    cart = db.query(Cart).filter(
        Cart.user_id == user_id,
        Cart.is_deleted == False
    ).first()

    if not cart:
        cart = Cart(user_id=user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    return cart


# --- Cart Items ---

def get_cart_item(db: Session, cart_id: int, product_id: int):
    return db.query(CartItem).filter(
        CartItem.cart_id == cart_id,
        CartItem.product_id == product_id,
        CartItem.is_deleted == False
    ).first()

def get_cart_item_by_id(db: Session, item_id: int):
    return db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.is_deleted == False
    ).first()

def add_item_to_cart(db: Session, cart_id: int, data: CartItemCreate):
    # if product already in cart, increase quantity
    existing_item = get_cart_item(db, cart_id, data.product_id)

    if existing_item:
        existing_item.quantity += data.quantity
        db.commit()
        db.refresh(existing_item)
        return existing_item

    # otherwise create new cart item
    item = CartItem(
        cart_id=cart_id,
        product_id=data.product_id,
        quantity=data.quantity
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def update_cart_item(db: Session, item_id: int, data: CartItemUpdate):
    item = get_cart_item_by_id(db, item_id)
    if not item:
        return None
    item.quantity = data.quantity
    db.commit()
    db.refresh(item)
    return item

def remove_cart_item(db: Session, item_id: int):
    item = get_cart_item_by_id(db, item_id)
    if not item:
        return None
    item.is_deleted = True
    db.commit()
    return item

def clear_cart(db: Session, cart_id: int):
    items = db.query(CartItem).filter(
        CartItem.cart_id == cart_id,
        CartItem.is_deleted == False
    ).all()
    for item in items:
        item.is_deleted = True
    db.commit()