import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


load_dotenv()

# this is the database connection string
SQLALCHEMY_DATABASE_URL=os.getenv("db_connector")


# this is used to create a  connection engine with the database

engine=create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread':False}
)

sessionlocal=sessionmaker(bind=engine,autoflush=False, autocommit=False)

Base=declarative_base()
