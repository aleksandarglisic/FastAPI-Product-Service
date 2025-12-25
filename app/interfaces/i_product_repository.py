from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.product import Product
from app.schemas.product import ProductCreate


class IProductRepository(ABC):
    @abstractmethod
    def create_products(self, products: List[ProductCreate]) -> int:
        pass

    @abstractmethod
    def get_product_by_name(self, name: str) -> Optional[Product]:
        pass
