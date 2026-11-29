from sqlalchemy import create_engine
from sqlalchemy import event
from sqlalchemy.orm import sessionmaker

engine = create_engine(
    "sqlite:///sporthours.db",
    echo=False
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()