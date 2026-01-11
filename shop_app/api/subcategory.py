from fastapi import APIRouter, Depends, HTTPException
from shop_app.database.models import SubCategory
from shop_app.database.schema import SubCategoryOutSchema, SubCategoryInputSchema
from shop_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategories_router = APIRouter(prefix='/subcategory',tags=['SubCategories'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@subcategories_router.post('/', response_model=SubCategoryOutSchema)
async def created_subcategory(subcategory: SubCategoryInputSchema, db: Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())
    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db


@subcategories_router.get('/', response_model=List[SubCategoryOutSchema])
async def list_subcategory(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()

@subcategories_router.get('/{subcategory_id}/', response_model=SubCategoryOutSchema)
async def detail_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(status_code=400, detail='Нет такого ID')

    return subcategory_db


@subcategories_router.put('/{subcategory_id}/', response_model=dict)
async def update_subcategory(subcategory_id: int, subcategory: SubCategoryInputSchema,
                          db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='Нет такого ID', status_code=400)

    for subcategory_key, subcategory_value in subcategory.dict().items():
        setattr(subcategory_db, subcategory_key, subcategory_value)

    db.commit()
    db.refresh(subcategory_db)
    return {'massage': 'Категори озгорулду'}


@subcategories_router.delete('/{subcategory_id}/', response_model=dict)
async def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='Мындай категори жок', status_code=400)

    db.delete(subcategory_db)
    db.commit()
    return {'message': 'Категори удалить болду'}
