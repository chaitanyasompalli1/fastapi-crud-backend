from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
password = ""
db_url = f"postgresql://postgres:{password}@localhost:5432/testdb"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False,autoflush=False,bind=engine)