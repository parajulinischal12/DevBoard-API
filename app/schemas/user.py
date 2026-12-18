from datetime import datetime
from pydantic import BaseModel , ConfigDict , EmailStr , Field


class UserCreate(BaseModel):
  username : str = Field(min_length=3,max_length=50)
  email : EmailStr
  password : str = Field(min_length=8)

class UserUpdate(BaseModel):
  first_name : str | None = Field(default=None , max_length=50)
  last_name : str | None = Field(default = None , max_length=50)


class UserResponse(BaseModel):
  id : int
  username : str
  email : EmailStr
  first_name : str | None
  last_name : str | None
  is_active : bool
  created_at : datetime

  model_config = ConfigDict(from_attributes=True)