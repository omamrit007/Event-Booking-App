from pydantic import BaseModel

from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    password: str
    role: str  # 'organizer' or 'customer'

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(UserBase):
    id: int
    name:str
    role: str

    class Config:
        orm_mode = True
