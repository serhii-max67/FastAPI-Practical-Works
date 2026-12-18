from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, get_db

# Автоматичне створення таблиць у файлі app.db
models.Base.metadata.create_all(bind=engine)

app = FastAPI()
DbSession = Annotated[Session, Depends(get_db)]

# 1. CREATE - створення нового запису
@app.post("/products/", response_model=schemas.ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(product: schemas.ProductCreate, db: DbSession):
    new_product = models.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# 2. READ ALL – отримання списку всіх записів
@app.get("/products/", response_model=list[schemas.ProductRead])
def get_products(db: DbSession):
    return db.query(models.Product).all()

# 3. READ ONE – отримання одного запису за ID
@app.get("/products/{product_id}", response_model=schemas.ProductRead)
def get_product(product_id: int, db: DbSession):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Запис не знайдено")
    return product

# 4. UPDATE – часткове або повне оновлення запису
@app.put("/products/{product_id}", response_model=schemas.ProductRead)
def update_product(product_id: int, product_data: schemas.ProductUpdate, db: DbSession):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Запис не знайдено")

    for field, value in product_data.model_dump(exclude_unset=True).items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)
    return product

# 5. DELETE – видалення запису
@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: DbSession):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Запис не знайдено")

    db.delete(product)
    db.commit()
    return None

@app.get("/about")
def read_about():
    return {
        "name": "Сергій",
        "surname": "Неміш",
        "group": "КІПЗз-23-1",
        "subject_area": "Інтернет-магазин електроніки"
    }