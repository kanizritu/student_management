from sqlalchemy import  create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL="postgresql+psycopg2://student_database_nhb8_user:HQBIkflZ379nD4ciEymJQT1uGCu1rL09@dpg-dcq9mhjrjlhs73fl13n0-a.oregon-postgres.render.com/student_database_nhb8"
engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()