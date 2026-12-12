from sqlalchemy.orm import Session
import schemas, ORMmodels


# GET ALL EMPLOYEES
def get_employees(db: Session):
    # Applying DB query on Employee table to get all records
    return db.query(ORMmodels.Employee).all()


# GET SINGLE EMPLOYEE
def get_employee(db: Session, emp_id: int):
    # .first() gives the first record of the query result
    return (
        db.query(ORMmodels.Employee)
        .filter(ORMmodels.Employee.id == emp_id)
        .first()
    )


# CREATE EMPLOYEE
def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = ORMmodels.Employee(name=employee.name,email=employee.email)
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


# UPDATE EMPLOYEE
def update_employee(db: Session, emp_id: int, employee: schemas.EmployeeUpdate):

    # First check whether employee exists
    db_employee = (db.query(ORMmodels.Employee).filter(ORMmodels.Employee.id == emp_id).first())

    # If employee exists, update the record
    if db_employee:
        db_employee.name = employee.name
        db_employee.email = employee.email

        db.commit()
        db.refresh(db_employee)

    return db_employee


# DELETE EMPLOYEE
def delete_employee(db: Session, emp_id: int):

    # Check whether employee exists
    db_employee = (db.query(ORMmodels.Employee).filter(ORMmodels.Employee.id == emp_id).first())

    # If employee exists, delete the record
    if db_employee:
        db.delete(db_employee)
        db.commit()

    return db_employee

        
        

    
    
