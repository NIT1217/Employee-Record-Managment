from pydantic import BaseModel,Field,EmailStr
from typing import Annotated, Optional


class EmployeeBase(BaseModel):
    name:str
    email:EmailStr
    
    
class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(EmployeeBase):
    pass 


# data is shared to the user- getmethod
class EmployeeOut(EmployeeBase):
    id:int
    
    
    class Config:
        orm_mode=True
        
    
    
    
