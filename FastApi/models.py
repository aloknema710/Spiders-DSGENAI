from sqlalchemy import Column, Integer,String,Boolean
from database import Base

class User(Base):
    __tablename__='users'

    # id=Column(Integer,primary_key=True,index=True)
    # name=Column(String(100))
    # age=Column(Integer)
    # adress=Column(String(200))
    # email=Column(String(100),unique=True,index=True)

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),unique=True)
    email=Column(String(100),unique=True,index=True)
    age=Column(Integer())
    first_name = Column(String(50))
    last_name = Column(String(50))
    address = Column(String(100))
    password = Column(String(50))
    isactive = Column(Boolean(),default=True)
    role = Column(String(50))