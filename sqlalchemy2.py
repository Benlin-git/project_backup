from sqlalchemy import text, create_engine, MetaData, Table, Column, Integer, String, ForeignKey, insert, select
from sqlalchemy.orm import Session, DeclarativeBase, sessionmaker, foreign, relationship


# base = DeclarativeBase()
class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'user_account1'
    id = Column(Integer, primary_key=True, autoincrement=True, )
    name = Column(String)
    fullname = Column(String)
    addresses = relationship('Address', back_populates='user')

    def __repr__(self):
        return f"<User(name={self.name}, fullname={self.fullname})>"


class Address(Base):
    __tablename__ = 'address1'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('user_account1.id'), nullable=True, )
    email_address = Column(String, nullable=False)
    user = relationship('User', back_populates='addresses')


if __name__ == "__main__":
    engine = create_engine(r"sqlite+pysqlite:///C:\Users\BENLIN\Desktop\Sqlite3\my_db.db", echo=True)

Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
with Session() as session:

    ben1 = Address(email_address="1@gmail.com")
    ben2 = Address(email_address="2@gmail.com")
    ben3 = Address(email_address="3@gmail.com")
    user = User(name="Ben", fullname="Benlin")
    stef1 = User(name="Stef", fullname="Steafo")
    stef2 = User(name="Bin", fullname="Binesh")
    session.add(ben1)
    session.add(ben2)
    session.add(ben3)
    session.add(user)
    session.add(stef1)
    session.add(stef2)
    user = User(name="Ben", fullname="Benlin")
    user.addresses = [Address(email_address="2@gmail.com")]
    session.add(user)
    session.commit()