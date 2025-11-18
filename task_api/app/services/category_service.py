from app.models.category_model import Category
 
 
def get_category_items(db: Session):
    inventory = db.query(Category).all()
    return inventory
 
def get_category_id(category_id: int, db: Session):

    id_category = db.query(Category).filter(Category.id == category_id).first()

    return id_category
