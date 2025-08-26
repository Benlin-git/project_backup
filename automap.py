from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import Session
from sqlalchemy import create_engine

Base = automap_base()

engine = create_engine(r"sqlite+pysqlite:///C:\Users\BENLIN\Desktop\Sqlite3\invitee_db.db")

Base.prepare(autoload_with=engine)


User = Base.classes.user
Address = Base.classes.address