from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session, session
import models
from database import engine,SessionLocal
import schema, query
from routers import auth

app=FastAPI()

#create tables

models.Base.metadata.create_all(bind=engine)


app.include_router(auth.router)


#dependency

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/users/',response_model=list[schema.UserResponse])
def get_users(db:session = Depends(get_db)):
    return db.query(models.User).all()


@app.post('/users/',response_model=schema.UserResponse)
def create_user(user:schema.UserCreate, db: session = Depends(get_db)):
    db_user = models.User(name=user.name,email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# GET - Single user
@app.get("/users/{user_id}", response_model=schema.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.put("/users/{user_id}",response_model=schema.UserResponse)
def update_user(user_id: int, user_data:schema.UserUpdate,db:Session=Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User Not Found")
    
    user.name = user_data.name
    user.email = user_data.email
    db.commit()
    db.refresh(user)
    return user



@app.delete("/users/{user_id}")
def delete_user(user_id:int,db:Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User Not Found")
    db.delete(user)
    db.commit()
    return {"message: User Deleted Succesfully"}