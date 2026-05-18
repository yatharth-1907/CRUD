from pymongo import AsyncMongoClient
from logger import logger
from bson.json_util import dumps
import json
from app.core import config

client=None
db=None

def connect_to_mongo():
    global client, db
    try:
        client=AsyncMongoClient(config.MONGO_URI, maxPoolSize=10, minPoolSize=3)
        db= client[config.MONGO_DB_NAME]
        logger.info("Connected to MongoDB successfully")
    except Exception as e:
        logger.error(f"Error in connecting to MongoDB: {e}")
        return None

def get_db():
    if db is None:
        connect_to_mongo()
    return db

    
async def add_record(db,collection_name,record):
    try:
        collection=db[collection_name]
        result=await collection.insert_one(record)
        logger.info(f"Record added with id: {result.inserted_id}")
        return result.inserted_id
    except Exception as e:
        logger.error(f"Error in adding record: {e}")
        return None
    
async def get_record(db,collection_name,query):
    try:
        collection=db[collection_name]
        record=await collection.find_one(query)
        logger.info(f"record retrieved:{record}")
        return record
    except Exception as e:
        logger.error(f"Error in retrieving record: {e}")
        return None 
    
async def get_all_records(db,collection_name):
    try:
        collection= db[collection_name]
        records=collection.find()
        records= await records.to_list()
        logger.info(f"All records retrieved: {records}")
        return records
    except Exception as e:
        logger.error(f"Error in retrieving all the records: {e}")
        return []
    
async def update_record(db,collection_name,query,update):
    try :
        collection= db[collection_name]
        result=await collection.update_one(query,{"$set":update})
        logger.info(f"Record updated: {result.modified_count} document modified")
        return result.modified_count
    except Exception as e:
        logger.error(f"Error in updating record: {e}")
        return None
    
async def delete_record(db,collection_name,query):
    try:
        collection=db[collection_name]
        result=await collection.delete_one(query)
        logger.info(f"Record deleted: {result.deleted_count} document deleted")
        return result.deleted_count
    except Exception as e:
        logger.error(f'Error in deleting record: {e}')
        return None
    
def serialize_mongo_doc(doc):
    doc= json.loads(dumps(doc))
    return doc

def disconnect_from_mongo():
    try:
        client.close()
        logger.info("Disconnected from MongoDB successfully")
    except Exception as e:
        logger.error(f"Error in disconnecting from MongoDB: {e}")