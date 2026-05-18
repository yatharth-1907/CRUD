
from app.api.mongo_connect_api import router as mongo_router
from fastapi import FastAPI
from contextlib import asynccontextmanager

from logger import logger 

from app.db.mongo_connect import disconnect_from_mongo, connect_to_mongo

@asynccontextmanager
async def lifespan(app: FastAPI):
    connect_to_mongo()
    yield
    disconnect_from_mongo()
    
    
app = FastAPI(lifespan=lifespan)
app.include_router(mongo_router, tags= ["MongoDB CRUD Operations"])



    

    
