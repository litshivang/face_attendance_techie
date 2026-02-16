from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Declarative base for all ORM models.

    Centralizing the Base ensures:
    - Clean metadata management
    - Safe table creation
    - Seamless migrations later (Alembic)
    """
    pass
