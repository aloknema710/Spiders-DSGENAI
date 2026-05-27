from pydantic import BaseModel

#post
class UserCreate(BaseModel):
    name:str

    email:str

#get
class UserResponse(UserCreate):
    id:int

class UserUpdate(BaseModel):
    name:str

    email:str

class Config:
    orm_mode=True