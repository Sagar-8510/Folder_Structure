
from pydantic import BaseModel


class UserCreate(BaseModel):
    name : str
    address : str
    phone : int
    age : int


class UserUpdate(BaseModel):
    name : str
    address:str
    phone:int
    age:int


