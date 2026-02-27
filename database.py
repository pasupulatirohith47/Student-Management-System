from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:root@localhost:5432/Student_Management_System"

engine = create_engine(db_url)
SessionLocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)