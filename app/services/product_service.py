from typing import List

from app.interfaces.i_product_repository import IProductRepository
from app.schemas.product import ProductCreate, ProductResponse


class ProductService:
    def __init__(self, repository: IProductRepository):
        self.repository = repository

    def create_products(self, products: List[ProductCreate]) -> int:
        return self.repository.create_products(products)

    def get_product_by_name(self, name: str) -> ProductResponse:
        product = self.repository.get_product_by_name(name)

        if not product:
            return None

        return ProductResponse.model_validate(product)
