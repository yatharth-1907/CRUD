import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    
    MONGO_URI= os.getenv("MONGO_URI")
    MONGO_DB_NAME= os.getenv("MONGO_DB_NAME")
    MONGO_COLLECTION_NAME= os.getenv("MONGO_COLLECTION_NAME")
    
config=Config()