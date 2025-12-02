
import uvicorn

from mongoengine import *
from fastapi import FastAPI
from v1.routes import router as v1_router
from v1.config import connect


app = FastAPI()


app.include_router(v1_router, prefix="/api/v1")

if __name__ == "__main__":
    
    uvicorn.run("run:app", host="127.0.0.1", port=8000, reload=True)



