from pydantic import BaseModel, EmailStr, constr


class RegisterSchema(BaseModel):
    fullname: str
    username: str
    email: EmailStr
    password: constr(min_length=8, max_length=72)


class LoginSchema(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id_user: int
    fullname: str
    username: str
    email: EmailStr
    role_id: int

    class Config:
        from_attributes = True