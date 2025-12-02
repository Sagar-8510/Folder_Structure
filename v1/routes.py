

import os


from fastapi import FastAPI,APIRouter,HTTPException,Response
from core.service_handler.user import create_user,get_all_users,update,delete
from .models import User
from .serializers import UserCreate,UserUpdate
from typing import Optional
from dotenv import load_dotenv



router=APIRouter()

load_dotenv()

@router.post("/user")
def add_user(request:UserCreate):
    result=create_user(request)
   
    return Response(status_code=201,content="User added")


@router.get("/user")
def all_users(search:Optional[str]=None):
    try:
        
        return get_all_users(search)
    
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")

    
@router.put("/user")
def update_user(search:Optional[str]=None,user:UserUpdate=UserUpdate):
    try:
        return update(search,user)
    
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")
    

@router.delete("/user")
def delete_user(search:Optional[str]=None):
    try:
        return delete(search)
    
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")

    
    
@router.get("/env")
def get_env_variable():
    try:
        secret_key=os.getenv("SECRET_KEY")
        database_url=os.getenv("DATABASE_URL")
        return {"SECRET_KEY":secret_key,"DATABASE_URL":database_url}
        
   
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")
    




