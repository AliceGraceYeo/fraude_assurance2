from sqlalchemy import Column, Integer, String, BigInteger
from app.database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    patient_external_id = Column(BigInteger, unique=True)

    age = Column(Integer)
    gender = Column(String)

    city = Column(String)
    state = Column(String)