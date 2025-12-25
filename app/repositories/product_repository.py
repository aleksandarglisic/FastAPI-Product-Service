from sqlalchemy.orm import Session
from typing import List, Optional
from app.interfaces.i_product_repository import IProductRepository
from app.models.product import Product
from app.schemas.product import ProductCreate


class ProductRepository(IProductRepository):
    def __init__(self, db: Session):
        self.db = db

    def create_products(self, products: List[ProductCreate]) -> int:
        objs = [Product(**p.model_dump()) for p in products]
        self.db.add_all(objs)
        self.db.commit()
        return len(objs)

    def get_product_by_name(self, name: str) -> Optional[Product]:
        return self.db.query(Product).filter(Product.name == name).first()
