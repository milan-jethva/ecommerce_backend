from sqlalchemy.orm import Session
from app.models.product import Product
from app.models.category import Category
from app.schemas.product import ProductCreate, ProductUpdate, CategoryCreate

# --- Category CRUD ---

def create_category(db: Session, data: CategoryCreate):
    category = Category(
        name=data.name,
        description=data.description
    )
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

def get_all_categories(db: Session):
    return db.query(Category).filter(
        Category.is_deleted == False
    ).all()

def get_category_by_id(db: Session, category_id: int):
    return db.query(Category).filter(
        Category.id == category_id,
        Category.is_deleted == False
    ).first()

def get_category_by_name(db: Session, name: str):
    return db.query(Category).filter(
        Category.name == name,
        Category.is_deleted == False
    ).first()

# --- Product CRUD ---

def create_product(db: Session, data: ProductCreate):
    product = Product(
        name=data.name,
        description=data.description,
        price=data.price,
        stock=data.stock,
        category_id=data.category_id
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_all_products(db: Session, skip: int = 0, limit: int = 10):
    return db.query(Product).filter(
        Product.is_deleted == False
    ).offset(skip).limit(limit).all()

def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(
        Product.id == product_id,
        Product.is_deleted == False
    ).first()

def update_product(db: Session, product_id: int, data: ProductUpdate):
    product = get_product_by_id(db, product_id)
    if not product:
        return None

    # only update fields that were actually sent
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)
    return product

def delete_product(db: Session, product_id: int):
    product = get_product_by_id(db, product_id)
    if not product:
        return None

    # soft delete
    product.is_deleted = True
    db.commit()
    return product