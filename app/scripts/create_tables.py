from sqlalchemy import inspect

from app.db.base import Base
from app.db.database import engine

# Import all ORM models
import app.models

Base.metadata.create_all(bind=engine)

inspector = inspect(engine)

print("Tables created:")
for table in inspector.get_table_names():
    print(f" - {table}")