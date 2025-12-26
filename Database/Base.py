from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import declarative_base
from .conn import engine

Base = declarative_base()

class CLient(Base):
    __tablename__ = 'clients'

    id = Column('id', Integer, primary_key=True, index=True)
    first_name = Column('first_name', String)
    last_name = Column('last_name', String)
    age = Column('age', Integer)
    phone = Column('phone', Integer)

    def __init__(self, first_name, last_name, age, phone):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.phone = phone

Base.metadata.create_all(bind=engine)