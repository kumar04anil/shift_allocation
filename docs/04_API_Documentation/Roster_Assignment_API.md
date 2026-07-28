Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* API_Standards.md
* ../07_Modules/Roster_Assignment/Roster_Assignment_Module.md
* ../07_Modules/Roster/Roster_Module.md
* ../07_Modules/Employee/Employee_Module.md
* ../07_Modules/Shift/Shift_Module.md

# Roster Assignment API

---

# Table of Contents

1. Overview
2. Base URL
3. Endpoints Summary
4. Create Assignment
5. Get Assignment
6. List Assignments
7. Query Parameters
8. Success Responses
9. Error Responses
10. Validation Rules
11. Business Rules
12. Current Assignment Workflow
13. Future APIs
14. Version Scope
15. Change History

---

# 1. Overview

The Roster Assignment API manages employee allocation to a roster.

It validates employee availability, shift existence and roster existence before creating an assignment.

This module provides the manual assignment capability that will later be used by the Allocation Engine.

All APIs follow the standards defined in **API_Standards.md**.

---

# 2. Base URL

```text
/api/v1/roster-assignments
```

---

# 3. Endpoints Summary

| Method | Endpoint                           | Description       |
| ------ | ---------------------------------- | ----------------- |
| POST   | /roster-assignments                | Create Assignment |
| GET    | /roster-assignments                | List Assignments  |
| GET    | /roster-assignments/{assignmentId} | Get Assignment    |

---

# 4. Create Assignment

### Endpoint

```http
POST /roster-assignments
```

### Purpose

Creates an employee assignment for a roster.

### Processing Sequence

1. Validate Roster.
2. Validate Employee.
3. Validate Shift.
4. Check duplicate assignment.
5. Generate Assignment Business ID.
6. Persist Assignment.

### Success

* HTTP 201 Created

### Failure

* HTTP 404 Employee Not Found
* HTTP 404 Shift Not Found
* HTTP 404 Roster Not Found
* HTTP 409 Duplicate Assignment
* HTTP 422 Validation Error

---

# 5. Get Assignment

### Endpoint

```http
GET /roster-assignments/{assignmentId}
```

### Purpose

Returns a single roster assignment using the Assignment Business ID.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Assignment Not Found

---

# 6. List Assignments

### Endpoint

```http
GET /roster-assignments
```

### Purpose

Returns paginated roster assignment records.

Supports searching, filtering and sorting.

### Success

* HTTP 200 OK

---

# 7. Query Parameters

| Parameter       | Purpose                     |
| --------------- | --------------------------- |
| page            | Page Number                 |
| page_size       | Records Per Page            |
| search          | Search Assignment           |
| sort_by         | Sort Field                  |
| sort_order      | asc / desc                  |
| roster_id       | Filter by Roster            |
| employee_id     | Filter by Employee          |
| shift_id        | Filter by Shift             |
| assignment_date | Filter by Assignment Date   |
| is_leave        | Filter Leave Assignments    |
| is_week_off     | Filter Week-Off Assignments |

---

# 8. Success Responses

| Status | Meaning            |
| ------ | ------------------ |
| 200    | Request Successful |
| 201    | Assignment Created |

---

# 9. Error Responses

| Status | Meaning                                         |
| ------ | ----------------------------------------------- |
| 400    | Bad Request                                     |
| 404    | Employee, Shift, Roster or Assignment Not Found |
| 409    | Duplicate Assignment                            |
| 422    | Validation Error                                |
| 500    | Internal Server Error                           |

---

# 10. Validation Rules

Current validations

* Employee must exist.
* Shift must exist.
* Roster must exist.
* Duplicate assignment is not allowed.
* Mandatory request validation.
* Assignment Business ID is generated automatically.

---

# 11. Business Rules

| Rule ID | Description                                           |
| ------- | ----------------------------------------------------- |
| RAS-001 | Business ID must be unique.                           |
| RAS-002 | Employee cannot be assigned twice to the same roster. |
| RAS-003 | Assignment requires valid Employee, Shift and Roster. |
| RAS-004 | Leave and Week-Off indicators must be preserved.      |

---

# 12. Current Assignment Workflow

Employee

↓

Roster Validation

↓

Shift Validation

↓

Duplicate Validation

↓

Business ID Generation

↓

Database Persistence

↓

Assignment Response

This workflow represents the current manual assignment process. Future versions will reuse these validations inside the Allocation Engine.

---

# 13. Future APIs

Planned

* Update Assignment
* Delete Assignment
* Bulk Assignment
* Swap Assignments
* Move Assignment
* Assignment History
* Allocation Preview
* Auto Assignment

---

# 14. Version Scope

### Included in Version 1.0

* Endpoint Reference
* Validation Rules
* Assignment Workflow
* Business Rules
* Query Parameters

### Planned for Version 1.1

* Request JSON Examples
* Response JSON Examples
* Error Payload Examples
* Curl Commands
* Postman Collection Reference
* Assignment Sequence Diagram
* Allocation Engine Integration Flow

---

# 15. Change History

| Version | Date       | Author          | Description                                 |
| ------- | ---------- | --------------- | ------------------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Roster Assignment API documentation |
