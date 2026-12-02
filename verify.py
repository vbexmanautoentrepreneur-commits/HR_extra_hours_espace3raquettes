from sqlalchemy import inspect
from sqlalchemy import create_engine
engine = create_engine("sqlite:///sporthours.db", echo=False)
inspector = inspect(engine)

print(inspector.get_unique_constraints("timesheets"))