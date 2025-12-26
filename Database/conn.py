from sqlalchemy import create_engine
from  sqlalchemy.orm import sessionmaker

database_url = 'sqlite:///Clients.db'

engine = create_engine(database_url)

SESSION = sessionmaker(bind=engine)