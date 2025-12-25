import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.db.database import Base, get_db

TEST_DB_URL = "sqlite:///:memory:"
engine = create_engine(
    TEST_DB_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture()
def client():
    with TestClient(app) as c:
        yield c


def test_create_product_api(client):
    response = client.post("/products", json={"products": [{"name": "Monitor", "price": 200}]})
    assert response.status_code == 201
    assert response.json()["stored"] == 1


def test_create_products_api(client):
    response = client.post("/products", json={"products": [{"name": "Keyboard", "price": 20}, {"name": "Mouse", "price": 20}]})
    assert response.status_code == 201
    assert response.json()["stored"] == 2


def test_get_product_api(client):
    client.post("/products", json={"products": [{"name": "Monitor", "price": 600}]})
    response = client.get("/products/Monitor")
    assert response.status_code == 200
    assert response.json()["name"] == "Monitor"


def test_get_nonexistent_product_api(client):
    response = client.get("/products/Unknown")
    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}


def test_get_product_with_duplicates_api(client):
    client.post("/products", json={"products": [{"name": "Laptop", "price": 1000}]})
    client.post("/products", json={"products": [{"name": "Laptop", "price": 1500}]})

    response = client.get("/products/Laptop")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Laptop"
    assert data["price"] == 1000
