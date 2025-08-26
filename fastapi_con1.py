from sqlalchemy import text, create_engine, MetaData, Table, Column, Integer, String, ForeignKey, insert
from sqlalchemy.orm import Session, DeclarativeBase, sessionmaker

# base = DeclarativeBase()
class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'user_account1'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    fullname = Column(String)

    def __repr__(self):
        return f"<User(name={self.name}, fullname={self.fullname})>"


class Address(Base):
    __tablename__ = 'address1'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    email_address = Column(String, nullable=False)
