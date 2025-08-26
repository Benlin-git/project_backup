from sqlalchemy import text, create_engine
from sqlalchemy.orm import Session

engine1 = create_engine(r"sqlite+pysqlite:///C:\Users\BENLIN\Desktop\Sqlite3\my_db.db")

stmt = text("SELECT x, y FROM example_1")
with Session(engine1) as session:
     result = session.execute(stmt)
     for row in result:
        print(f"x: {row.x}  y: {row.y}")