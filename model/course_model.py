from tokenize import String

from sqlalchemy import Column,Integer,DateTime,String

from database import Base,engine


class Course(Base):
    __tablename__="courses"
    id=Column(Integer,primary_key=True)
    name=Column(String(100),nullable=False)
    description=Column(String(100))
    code=Column(String(100))