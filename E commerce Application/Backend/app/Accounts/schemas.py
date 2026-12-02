from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    email:str
    is_active: bool = True
    is_admin:bool = False
    is_Verified: bool = False
class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id:int
    model_config = {"from_attributes":True}

class UserLogin(BaseModel):
    email:str
    password:str

class PasswordChangeRequest(BaseModel):
    old_password: str = Field(...)
    new_password:str = Field(..., min_length=8)

    @field_validator("new_password")
    @classmethod
    def validate_new_password_strength(cls,value:str) -> str:
        if value.lower() == value or value.upper() = value