from fastapi import APIRouter, HTTPException
from dotenv import load_dotenv
from logger import logger

from app.core.config import config
from app.db.mongo_connect import *
from app.schemas.employee_salary_schema import *

router= APIRouter()

#Load environment Variable 
load_dotenv()

#Connect to MongoDB
db= get_db()

@router.post("/add")
async def create_employee_salary(employee_salary:EmployeeSalary):
    record= employee_salary.model_dump()
    record_id= await add_record(db,config.MONGO_COLLECTION_NAME,record)
    if record_id:
        logger.info(f"Employee salary record created with id: {record_id}")
        return {"message": "Employee salary record creaated successfully", "id":str(record_id)}
    else:
        logger.error("Error in creating employee salary record")    
        raise HTTPException(status_code=500, detail="Error in creating employee salary record")
    
    
@router.get("/get/{employee_id}")
async def read_employee_salary(employee_id:str):
    query={"employee_id": employee_id}
    record= await get_record(db,config.MONGO_COLLECTION_NAME,query)
    if record:
        logger.info(f"Employee salary record retrieved for employee_id: {employee_id}")
        return serialize_mongo_doc(record)
    else:
        logger.error(f"Employee salary record not found for employee_id: {employee_id}")
        raise HTTPException(status_code=404, detail="Employee salary record not found")

@router.get("/get_all")
async def read_all_element():
    records= await get_all_records(db,config.MONGO_COLLECTION_NAME)
    if records:
        logger.info("All employee salary records retrieved successfully")
        return [serialize_mongo_doc(record) for record in records]
    else:
        logger.error("No employee salary records found")
        raise HTTPException(status_code=404, detail="No Employee salary records found")
    
@router.patch("/update/{employee_id}")
async def update_employee_salary(employee_id:str, employee_details: updateEmployeeSalary):
    query = {"employee_id": employee_id}
    update_data = employee_details.model_dump(exclude_unset=True)
    
    result = await update_record(db, config.MONGO_COLLECTION_NAME, query, update_data)
    if result:
        logger.info(f"Employee salary record updated for employee_id: {employee_id}")
        return {"message": "Employee salary record updated successfully"}
    else:
        logger.error(f"Employee salary record not found for employee_id: {employee_id}")
        raise HTTPException(status_code=404, detail="Employee salary record not found")
    
@router.delete("/delete/{employee_id}")
async def delete_employee_salary(employee_id:str):
    query= {"employee_id": employee_id}
    result= await delete_record(db,config.MONGO_COLLECTION_NAME,query)
    if result:
        logger.info(f"Employee salary record deleted for employee_id: {employee_id}")
        return {"message": "Employee salary record deleted successfully"}   
    else:
        logger.error(f"Employee salary record not found for employee_id: {employee_id}")
        raise HTTPException(status_code=404, detail="Employee salary record not found")