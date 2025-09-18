from sqlalchemy import create_engine, Column, String, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///results.db")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Result(Base):
    __tablename__ = "results"
    job_id = Column(String, primary_key=True)
    content = Column(Text)

Base.metadata.create_all(engine)

def save_result(job_id, result):
    obj = Result(job_id=job_id, content=str(result))
    session.merge(obj)
    session.commit()

def get_result(job_id):
    r = session.get(Result, job_id)
    return eval(r.content) if r else None
