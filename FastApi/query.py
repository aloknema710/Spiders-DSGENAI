from sqlalchemy.orm import Session
import models, schema

#code of Post endpoint

def Create_user(db:Session,user:schema.UserCreate):
    db_user=models.User(
    name=user.name,
    email=user.email
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

#code for get endpoint
def get_users(db:Session):
    return db.query(models.User).all()