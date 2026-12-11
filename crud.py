from sqlalchemy.orm import  Session 
import schemas,ORMmodels


def get_employees(db:Session):
    #applying db query on Employee table to get all the record 
    return db.query(ORMmodels.Employee).all()


def get_employee(db :Session, emp_id:int):
    return  (
        db.query(ORMmodels.Employee)
        .filter(ORMmodels.Employee.id==emp_id)
        .first() 
    )
    
    
