Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

- 02_Architecture/Architecture.md
- 03_Development_Guidelines/Development_Standards.md
- 06_Business_Rules/Business_Rules.md

# Database Design

---

# 1. Purpose

This document describes the database architecture, entity relationships, naming conventions, indexing strategy, constraints, and data ownership within the Shift Allocation System.

The objective is to maintain a consistent, scalable, and production-ready relational database design.

---

# 2. Database Platform

Database

PostgreSQL

ORM

SQLAlchemy ORM

Primary Key Strategy

Auto Increment Integer

Business Identifier Strategy

BusinessIdSequence

---

# 3. Database Principles

The database follows these principles:

* Normalize business entities.
* Use surrogate primary keys.
* Expose Business IDs externally.
* Enforce integrity using foreign keys.
* Prevent duplicates using unique constraints.
* Keep business rules in the Service Layer.
* Keep database constraints focused on data integrity.

---

# 4. Entity Overview

Current entities:

* Employee
* Shift
* Roster
* Roster Assignment
* Leave
* BusinessIdSequence

Future entities:

* Attendance
* Holiday
* Notification
* Allocation History
* Shift Swap
* Audit Log

---

# 5. Employee

Purpose

Stores employee master information.

Primary Key

id

Business Key

employee_id

Relationships

Roster Assignment

Leave

Indexes

employee_id

employee_code

department

designation

---

# 6. Shift

Purpose

Stores shift definitions.

Primary Key

id

Business Key

shift_id

Relationships

Roster

Roster Assignment

Indexes

shift_id

shift_name

shift_date

---

# 7. Roster

Purpose

Stores weekly/daily roster information.

Primary Key

id

Business Key

roster_id

Relationships

Shift

Roster Assignment

Unique Constraint

Shift + Roster Date

Indexes

roster_id

shift_id

roster_date

status

---

# 8. Roster Assignment

Purpose

Stores employee allocations within a roster.

Primary Key

id

Business Key

assignment_id

Relationships

Roster

Employee

Shift

Unique Constraint

Roster + Employee

Indexes

assignment_id

roster_id

employee_id

shift_id

assignment_date

---

# 9. Leave

Purpose

Stores employee leave requests.

Primary Key

id

Business Key

leave_id

Relationships

Employee

Unique Constraint

Employee + Leave Date

Indexes

leave_id

employee_id

leave_date

status

---

# 10. BusinessIdSequence

Purpose

Maintains sequential business identifiers.

Primary Key

id

Unique Key

sequence_name

Used By

Employee

Shift

Roster

Roster Assignment

Leave

Future modules

---

# 11. Relationship Summary

Employee

↓

Roster Assignment

↓

Roster

↓

Shift

Employee

↓

Leave

BusinessIdSequence

↓

All Business Entities

---

# 12. Foreign Key Standards

Every foreign key references Business IDs rather than integer surrogate IDs where appropriate for business entities.

This improves readability while retaining internal integer primary keys for database efficiency.

---

# 13. Indexing Strategy

Indexes are created for:

* Business IDs
* Frequently searched fields
* Foreign keys
* Status fields
* Dates

Indexes are not created unnecessarily to avoid excessive write overhead.

---

# 14. Constraint Strategy

Database constraints enforce structural integrity.

Examples:

* Primary Keys
* Foreign Keys
* Unique Constraints
* Not Null Constraints

Business validations remain the responsibility of the Service Layer.

---

# 15. Data Ownership

| Entity             | Owner Module             |
| ------------------ | ------------------------ |
| Employee           | Employee Module          |
| Shift              | Shift Module             |
| Roster             | Roster Module            |
| Roster Assignment  | Roster Assignment Module |
| Leave              | Leave Module             |
| BusinessIdSequence | Shared Infrastructure    |

---

# 16. Performance Considerations

Current optimizations:

* Indexed business identifiers.
* Indexed foreign keys.
* Unique constraints on duplicate-sensitive data.
* Repository-based query isolation.

Future optimizations:

* Composite indexes based on query patterns.
* Query execution monitoring.
* Read replicas (if required).
* Database partitioning for historical allocation data.

---

# 17. Future Database Expansion

The schema has been designed to support future additions without major redesign.

Planned entities include:

* Attendance
* Holiday Calendar
* Notification Queue
* Allocation Audit
* Shift Swap
* Workforce Analytics
* Reporting
* AI Optimization History


## Change History

| Version | Date | Author | Description |
|---------|------------|-----------------|------------------------------|
| 1.0 | 2026-07-18 | Anil Kumar Sara | Initial document creation |