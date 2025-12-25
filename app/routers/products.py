from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.interfaces.i_product_repository import IProductRepository
from app.schemas.product import ProductCreateRequest, ProductResponse
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])


def get_product_service(db: Session = Depends(get_db)) -> ProductService:
    repo = ProductRepository(db)
    return ProductService(repo)


@router.post("", status_code=status.HTTP_201_CREATED)
def create_products_endpoint(
    payload: ProductCreateRequest,
    service: IProductRepository = Depends(get_product_service),
):
    count = service.create_products(payload.products)
    return {"stored": count}


@router.get("/{product_name}", response_model=ProductResponse)
def get_product_by_name_endpoint(
    product_name: str,
    service: IProductRepository = Depends(get_product_service),
):
    product = service.get_product_by_name(product_name)

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return product
