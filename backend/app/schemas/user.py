from pydantic import BaseModel, EmailStr
from datetime import datetime

# Base schema (shared fields)
class UserBase(BaseModel):
    name: str
    email: EmailStr

# Schema for creating user (POST)
class UserCreate(UserBase):
    name: str
    email: EmailStr

class UserResponse(UserBase):
    id: int
    is_active: bool
    is_deleted: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Schema for updating user (PUT)
class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None


# Schema for API responses (GET, POST response)
class UserOut(UserBase):
    id: int
    is_active: bool
    is_deleted: bool
    created_at: datetime

    class Config:
        from_attributes = True
