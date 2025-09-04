from pydantic import BaseModel, Field, EmailStr

class User(BaseModel):
    id: int = Field(ge=1)
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr

class CreateUserRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr

class CreateUserResponse(BaseModel):
    id: int
    message: str