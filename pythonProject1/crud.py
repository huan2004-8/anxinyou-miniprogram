from sqlalchemy.orm import Session
import models

def get_hotels(db: Session):
    return db.query(models.Hotel).all()