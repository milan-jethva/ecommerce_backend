Ecommerce API

A backend API for an ecommerce platform built with FastAPI and PostgreSQL.


What it does

Users can register, login, browse products, add items to cart, place orders. Admins can manage products, categories and orders.


Technologies

Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Redis, JWT, Passlib, Bcrypt, Docker, Pytest, Render


Run locally

git clone https://github.com/milan-jethva/ecommerce_backend.git
cd ecommerce-api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
docker-compose up
alembic upgrade head
uvicorn main:app --reload

Open http://localhost:8000/docs


Environment variables

Check .env.example for all required variables.


Tests

pytest tests/ -v