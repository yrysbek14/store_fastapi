from fastapi import APIRouter, Depends, HTTPException
from shop_app.database.models import ProductImage
from shop_app.database.schema import ProductImageOutSchema, ProductImageInputSchema
from shop_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


product_image_router = APIRouter(prefix='/product_image',tags=['ProductImage'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_image_router.post('/', response_model=ProductImageOutSchema)
async def created_product_image(pr_image: ProductImageInputSchema, db: Session = Depends(get_db)):
    pr_image_db = ProductImage(**pr_image.dict())
    db.add(pr_image_db)
    db.commit()
    db.refresh(pr_image_db)
    return pr_image_db


@product_image_router.get('/', response_model=List[ProductImageOutSchema])
async def list_product_image(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/{product_image_id/', response_model=ProductImageOutSchema)
async def detail_product_image(pr_image_id: int, db: Session = Depends(get_db)):
    pr_image_db = db.query(ProductImage).filter(ProductImage.id==pr_image_id).first()
    if not pr_image_db:
        raise HTTPException(status_code=400, detail='Нет такого ID')

    return pr_image_db


@product_image_router.put('/{product_image_id}/', response_model=dict)
async def update_product_image(pr_image_id: int, pr_image: ProductImageInputSchema,
                          db: Session = Depends(get_db)):
    pr_image_db = db.query(ProductImage).filter(ProductImage.id==pr_image_id).first()
    if not pr_image_db:
        raise HTTPException(detail='Нет такого ID', status_code=400)

    for pr_image_key, pr_image_value in pr_image.dict().items():
        setattr(pr_image_db, pr_image_key, pr_image_value)

    db.commit()
    db.refresh(pr_image_db)
    return {'massage': 'Категори озгорулду'}


@product_image_router.delete('/{product_image_id}/', response_model=dict)
async def delete_pr_image(pr_image_id: int, db: Session = Depends(get_db)):
    pr_image_db = db.query(ProductImage).filter(ProductImage.id == pr_image_id).first()
    if not pr_image_db:
        raise HTTPException(detail='Мындай категори жок', status_code=400)

    db.delete(pr_image_db)
    db.commit()
    return {'message': 'Категори удалить болду'}
