# Modelo User con email único
from sqlalchemy import Column, Integer, String
from app.core.database import Base
 
class Category(Base):
   __tablename__ = "categories"
   id = Column(Integer, primary_key=True, index=True)
   name = Column(String, index=True, nullable=False)
   description = Column(String, index=True, nullable=False)

   model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Work",
                "description": "Tasks related to work"
            }
        }
    }