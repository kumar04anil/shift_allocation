########Development roadmap#####
Here's the order I'd follow from here:
Phase 1 – Foundation
✅ Employee CRUD
✅ Search
✅ Pagination
⏳ Sorting
⏳ Repository layer
Phase 2 – Master Data
Shift Master
Weekly Off Master
Leave Types
Phase 3 – Operations
Roster Generation
Roster Update
Shift Assignment
Attendance Integration
Phase 4 – Intelligence
Auto Shift Optimizer
Fairness Engine
Rotation Engine
Phase 5 – Dashboard
Current Shift
Next Shift
Replacement Suggestions
Shortage Detection
Handover Dashboard

# Application as four major modules
Master Data
│
├── Employee        ✅
├── Shift           ← Next
├── Department
└── Designation

Operations
│
├── Leave
├── Shift Allocation
├── Attendance
└── Shift Swap

Planning
│
├── Auto Allocation Engine
├── Manual Allocation
└── Validation Engine

Dashboard
│
├── Current Shift
├── Next Shift
├── Replacement Suggestions
├── Coverage Analysis
└── Notifications



# Implementation of searching, Filtiring, Pagination
Get Employees
      ↓
Search
      ↓
Filter
      ↓
Validate Sort Field
      ↓
Validate Sort Order
      ↓
Sort
      ↓
Pagination
      ↓
Map Response

#To run application
uvicorn app.main:app --reload --port 8000
#To kill applicationctrl+c

# To open swagger Doc
http://127.0.0.1:8000/docs#/


# Shift API
POST   /api/v1/shifts
GET    /api/v1/shifts
GET    /api/v1/shifts/{shift_id}
PATCH  /api/v1/shifts/{shift_id}

# Roster generation Engine
POST /api/v1/roster/generate
#input
{
    "department":"Operations",
    "start_date":"2026-07-01",
    "end_date":"2026-07-31"
}
# Output
31-day roster
+
leave validation
+
rotation rules
+
minimum staffing
+
manager availability
+
handover validation

########################Installation#######################
# Postgres DB installation steps
pip install psycopg2-binary sqlalchemy alembic python-dotenv
# Install Postgres
brew install postgresql@16

pip install sqlalchemy psycopg2-binary alembic python-dotenv pydantic-settings




# start it
brew services start postgresql@16
# verify 
psql --version


############################## DataBase ##############################
# create DB
psql postgres
#check postgres is running
brew services list
#password for 
psql -U postgres
StrongPassword123!

postgres=# 
postgres=# CREATE ROLE shift_user WITH LOGIN PASSWORD 'StrongPassword123!';
CREATE ROLE

postgres=# CREATE DATABASE shift_allocation OWNER shift_user;
CREATE DATABASE

postgres=# GRANT ALL PRIVILEGES ON DATABASE shift_allocation TO shift_user;
GRANT

# Test connection
python -m app.scripts.test_connection


# Connect to postgres
psql -U shift_user -d shift_allocation -h localhost

Enter password 
StrongPassword123!

you will get 
shift_allocation=>

# To quit DB
\q
postgres=# \l

# List all table
\dt


#For DB configuration
app/
├── core/
│   └── config.py
│
└── db/
    ├── base.py
    ├── session.py
    └── database.py