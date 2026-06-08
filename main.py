from fastapi import FastAPI,Depends
from app.core.config import settings
from app.api.auth import router as auth_router
from app.api.products import router as products_router
from app.core.dependencies import get_current_active_user
from app.schemas.user import UserResponse
from app.api.cart import router as cart_router

from app.api.order import router as orders_router


app = FastAPI(
    title = "Ecommerce API",
    version="1.0.0",
)
app.include_router(auth_router)
app.include_router(products_router)

app.include_router(cart_router)
app.include_router(orders_router)
@app.get("/health")
def health_check():
    return {"status":"ok"}

@app.get("/me", response_model=UserResponse)
def get_me(current_user = Depends(get_current_active_user)):
    return current_user