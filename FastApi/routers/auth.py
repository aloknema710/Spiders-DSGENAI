from fastapi import APIRouter
from pydantic import BaseModel,Field
from models import User
from passlib.context import CryptContext

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt",deprecated=true])

class CreateUserRequest(BaseModel):
    name: str
    email:str
    first_name: str
    last_name: str
    address: str
    password: str
    role: str

@router.post('/auth')
def add_new_user(create_user_request: CreateUserRequest):
    new_user = User(
        name = create_user_request.name,
        email = create_user_request.email,
        first_name = create_user_request.first_name,
        last_name = create_user_request.last_name,
        address = create_user_request.address,
        password = pwd_context.hash(create_user_request.password),
        role = create_user_request.role,
    )
    return new_user