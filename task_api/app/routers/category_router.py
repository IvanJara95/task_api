# Endpoints de usuarios y healthcheck
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.core.database import SessionLocal
from app.core.logger import logger
from app.models.category_model import Category
from app.services.category_service import get_category_id, get_category_items
 
router = APIRouter(prefix="/category", tags=["Category"])
 
def get_db():
   db = SessionLocal()
   try:
       yield db
   finally:
       db.close()
 
@router.get("/")
def get_categories(db: Session = Depends(get_db)):
   all_categories = get_category_items(db)
   logger.info("Retrieved all categories %s", all_categories)
   return all_categories
 
@router.post("/")
def create_category(name: str, description: str, db: Session = Depends(get_db)):
   c = Category(name=name, description=description)
   db.add(c)
   db.commit()
   db.refresh(c)
   logger.info("Category created: %s", name)
   return c

@router.get("/idCategory")
def get_category_by_id(id: int, db: Session = Depends(get_db)):
   id_category = get_category_id(id, db)
   if not id_category:
       raise HTTPException(status_code=404, detail="Category not found")
   logger.info("Category retrieved by id: %s", id_category.name)
   return id_category

@router.put("/updateCategory")
def update_category(id: int, name: str, description: str, db: Session = Depends(get_db)):
   id_category = get_category_id(id, db)
   if not id_category:
       raise HTTPException(status_code=404, detail="Category not found")
   id_category.name = name
   id_category.description = description
   db.commit()
   db.refresh(id_category) 
   logger.info("Category updated: %s", name)
   return id_category

@router.delete("/deleteCategory")
def delete_category(id: int, db: Session = Depends(get_db)):
   id_category = get_category_id(id, db)
   if not id_category:
       raise HTTPException(status_code=404, detail="Category not found")
   db.delete(id_category)
   db.commit()
   logger.info("Category deleted: %s", id_category.name)
   return {"detail": "Category deleted"}

@router.get("/healthcheck")
def healthcheck(db: Session = Depends(get_db)):
   try:
       db.execute(text("SELECT 1"))
   except Exception as e:
       logger.error("Healthcheck DB connection failed: %s", e)
       raise HTTPException(status_code=503, detail="No hay conexion a la base de datos")
   logger.info("Healthcheck OK")
   return {"status": "ok", "database": "connected"}