from app.db.base import Base
from app.db.database import engine

# Import all models so SQLAlchemy registers them
from app.models.employee import Employee
from app.models.shift import Shift
from app.models.roster import Roster
from app.models.business_id_sequence import BusinessIdSequence
from app.models.roster_assignment import RosterAssignment
from app.models.leave import Leave

Base.metadata.create_all(bind=engine)

print("Tables created successfully.")