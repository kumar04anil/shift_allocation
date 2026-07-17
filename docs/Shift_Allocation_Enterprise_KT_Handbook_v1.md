# Shift Allocation System

## Enterprise Knowledge Transfer Handbook

**Version:** 1.0.0\
**Status:** Living Document\
**Source of Truth:** This Markdown file is the master documentation and
should be version controlled with the codebase.

------------------------------------------------------------------------

# Document Control

  Field          Value
  -------------- -----------------------------------------------
  Project        Shift Allocation System
  Backend        FastAPI
  ORM            SQLAlchemy 2.x
  Database       PostgreSQL 16
  Validation     Pydantic v2
  Architecture   API → Service → Repository → ORM → PostgreSQL

------------------------------------------------------------------------

# Documentation Strategy

This document evolves together with the application.

For every completed module we update:

-   Business requirements
-   Database design
-   SQLAlchemy models
-   Pydantic schemas
-   Repository layer
-   Service layer
-   API layer
-   Request/Response examples
-   Validation rules
-   Error handling
-   Testing scenarios
-   Sequence diagrams
-   Architecture diagrams
-   Future enhancements

------------------------------------------------------------------------

# Current Progress

## Completed

-   Employee Module
-   Shift Module

## In Progress

-   Leave Module

## Planned

-   Roster Module
-   Assignment Engine
-   Rotation Algorithm
-   Deployment
-   CI/CD
-   Monitoring

------------------------------------------------------------------------

# Repository Structure

``` text
app/
├── api/
├── services/
├── repositories/
├── models/
├── schemas/
├── db/
├── common/
├── utils/
└── main.py
```

------------------------------------------------------------------------

# Employee Module

## Business Rules

-   employee_code must be unique.
-   Employee creation is idempotent.
-   Repository performs all database access.
-   Service owns business logic and transactions.

## APIs

### Create Employee

`POST /api/v1/employees`

Example Request

``` json
{
  "employee_code": "EMP001",
  "employee_name": "John Smith",
  "designation": "Software Engineer",
  "department": "IT",
  "date_of_joining": "2024-01-10",
  "is_manager": false
}
```

Example Response

``` json
{
  "employee_id": "EMP000001",
  "employee_code": "EMP001",
  "employee_name": "John Smith",
  "designation": "Software Engineer",
  "department": "IT",
  "date_of_joining": "2024-01-10",
  "is_manager": false,
  "active": true
}
```

Other APIs

-   GET /api/v1/employees
-   GET /api/v1/employees/{employee_id}
-   PATCH /api/v1/employees/{employee_id}
-   DELETE /api/v1/employees/{employee_id}

------------------------------------------------------------------------

# Shift Module

## Implemented

-   CRUD
-   Validation
-   Search
-   Filter
-   Sorting
-   Pagination
-   PostgreSQL persistence

Business validations include:

-   Unique shift code
-   Unique shift name
-   Shift duration \<= 16 hours
-   Handover duration \< shift duration
-   Minimum staff \<= Maximum staff

------------------------------------------------------------------------

# Documentation Roadmap

Future chapters:

1.  Employee Module (Complete)
2.  Shift Module (Complete)
3.  Leave Module
4.  Roster Module
5.  Assignment Engine
6.  Database Design
7.  Deployment Guide
8.  CI/CD
9.  Monitoring
10. Troubleshooting

------------------------------------------------------------------------

# Version History

  Version   Date      Description
  --------- --------- -------------------------
  1.0.0     Initial   Created living handbook
