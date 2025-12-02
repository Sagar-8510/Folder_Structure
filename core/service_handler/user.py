

import traceback

from v1.models import User
from fastapi import HTTPException, Response,Query
from mongoengine.queryset.visitor import Q
from v1.config import logging

logger= logging.getLogger("fastapi_logger")



def create_user(request):
    try:
        
        if User.objects(name=request.name):
            raise HTTPException(status_code=400,detail="Name is already exist")
        
        elif User.objects(phone=request.phone):
            raise HTTPException(status_code=400,detail="Phone is already exist")
        
        # elif not (len(str(request.phone)==10)):
        #     raise HTTPException(status_code=400,detail="Phone number must be 10 digit")
       
        else:
            try:
                new_user=User(**request.dict())
                n=str(new_user.phone)
                if len(n)!=10 :
                    raise HTTPException(status_code=400,detail="Phone number must be 10 digit") 
                
                if not n.isdigit():
                    raise HTTPException(status_code=400,deatail="Phone must conatin only digits")
                
                
                if new_user.age<18 or new_user.age>80:
                    raise HTTPException(status_code=400,detail="Age must be in between 18-80")
                
                              
                else:
                    logger.debug(f"New User Data: {new_user.payload()}")
                    new_user.save()

            except Exception as e:
                raise Exception(f"{e}")
    
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")



def get_all_users(request):
    print(request,"------------")
    try:
        if request:
            # data=User.objects(name=request)
            data=User.objects(name=request) 
            logger.info(f"Search Result: {[i.payload() for i in data]}")
            return {"Data":[i.payload() for i in data]}
        
       
        else:
            
            data=User.objects()
            logger.debug(f"All Usera: {[i.payload() for i in data]}")
            return {"Data":[i.payload() for i in data]}

   

    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")
    

def update(request,user):
    print(request,"---")
    try:
        if request:
            data=User.objects(name=request).first()
            logger.info(f"Before update: {data.payload()}")
            if not data:
                return Response(status_code=404,content="User not found")
            
            else:
                
                data.update(**user.dict())
                data.reload()
                logger.info(f"Ater update: {data.payload()}")
                
                return Response(status_code=200,content="User updated successfully")
            
        else:
            data=User.objects()
            
            return {"Data":[i.payload() for i in data]}



    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")
    

def delete(request):
    try:
        if request:
            data=User.objects(name=request)
            if data:
                data.delete()
                return "Data deleted"
            
            else:
                return "Data not found"
        
        elif not request:
            data=User.objects()
            data.delete()
            return "All data deleted"
        
        

    except Exception as e:
        raise HTTPException(status_code=500,detail=f"{e}")