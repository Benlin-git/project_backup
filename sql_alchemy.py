
# import sqlalchemy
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


if __name__ == "__main__":
    engine = create_engine(r"sqlite+pysqlite:///C:\Users\BENLIN\Desktop\Sqlite3\my_db.db", echo=True)
    # conn = sqlite3.connect('C:/Users/BENLIN/Desktop/Sqlite3/my_db.db')
    # cursor = conn.cursor()
    # with cursor as cur :
    #     cur.execute("CREATE TABLE 'table1'('id' INT, 'name' TEXT, 'Mobile' INT, 'rsvp' TEXT);")
    # with engine.begin() as conn:
    #     conn.execute(
    #         text("INSERT INTO example_1 (x, y) VALUES (:x, :y)"),
    #         [{"x": 6, "y": 8}, {"x": 9, "y": 10}],
    #     )
    # metadata_obj = MetaData()

    # user_table = Table(
    #     "user_account",
    #     metadata_obj,
    #     Column("id", Integer, primary_key=True),
    #     Column("name", String(30)),
    #     Column("fullname", String),
    # )
    #
    # address_table = Table(
    #     "address",
    #     metadata_obj,
    #     Column("id", Integer, primary_key=True),
    #     Column("user_id", ForeignKey("user_account.id"), nullable=False),
    #     Column("email_address", String, nullable=False),
    # )
    # # metadata_obj.drop_all(engine)
    # metadata_obj.create_all(engine)
    # print(user_table.primary_key)
Base.metadata.create_all(engine)
Session = sessionmaker(bind= engine)

with Session() as session:

    user = User(name="Ben", fullname="Benlin")
    stef = User(name= "Stef", fullname = "steafo")
    ben = Address(email_address = "benlin@gmail.com")
    # insert_stmt = user_account1.insert().values(name='Ben', fullname='Benlin')
    # session.execute(insert_stmt)
    session.add(user)
    session.add(stef)
    session.commit()

    added_user = session.query(User)
    print(added_user)
    # stmt = (
    #     update(Address)
    #     .where(User.name == bindparam('benlin@gmail.com'))
    #     .values(name=bindparam('new_name'))