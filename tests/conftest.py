import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import app
from app.db.base import Base
from app.db.session import get_db

TEST_DATABASE_URL = "postgresql://postgres:password@localhost:5432/ecommerce_test"

engine = create_engine(TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(bind=engine)

@pytest.fixture(scope="session", autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture()
def db():
    connection = engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    yield session
    session.close()
    transaction.rollback()
    connection.close()

@pytest.fixture()
def client(db):
    def override_get_db():
        yield db
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()

@pytest.fixture()
def test_user(client):
    response = client.post("/auth/register", json={
        "email": "test@test.com",
        "username": "testuser",
        "password": "Test1234"
    })
    return response.json()

@pytest.fixture()
def auth_headers(client, test_user):
    response = client.post("/auth/login", json={
        "email": "test@test.com",
        "password": "Test1234"
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}