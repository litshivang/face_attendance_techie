from sqlalchemy import Column, String, LargeBinary
from app.domain.base import Base


class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    embedding = Column(LargeBinary, nullable=False)
