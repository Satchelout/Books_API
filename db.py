from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

sqlalchemy_database="postgresql://postgres:root@localhost:5432/Bookstore"

engine= create_engine(sqlalchemy_database)  #helps to connect with above db url

SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine) #helps to perform action on database

Base=declarative_base() #create the tables

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    Base.metadata.create_all(bind=engine)
