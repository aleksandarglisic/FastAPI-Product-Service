from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate


def test_create_product(test_db):
    repo = ProductRepository(test_db)
    products = [ProductCreate(name="Laptop", price=1500)]
    count = repo.create_products(products)
    assert count == 1


def test_create_products(test_db):
    repo = ProductRepository(test_db)
    products = [ProductCreate(name="Laptop", price=1000), ProductCreate(name="Monitor", price=250)]
    count = repo.create_products(products)
    assert count == 2


def test_get_product_by_name(test_db):
    repo = ProductRepository(test_db)
    repo.create_products([ProductCreate(name="Test", price=50)])
    product = repo.get_product_by_name("Test")
    assert product is not None
    assert product.name == "Test"


def test_get_nonexistent_product(test_db):
    repo = ProductRepository(test_db)
    product = repo.get_product_by_name("NonExistent")
    assert product is None


def test_get_product_with_duplicates(test_db):
    repo = ProductRepository(test_db)
    products = [
        ProductCreate(name="Notebook", price=10),
        ProductCreate(name="Notebook", price=12)
    ]
    repo.create_products(products)

    product = repo.get_product_by_name("Notebook")
    assert product is not None
    assert product.name == "Notebook"
    assert product.price == 10
