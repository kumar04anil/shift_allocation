Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* API_Standards.md
* ../07_Modules/Roster/Roster_Module.md
* ../07_Modules/Shift/Shift_Module.md

# Roster API

---

# Table of Contents

1. Overview
2. Base URL
3. Endpoints Summary
4. Create Roster
5. Get Roster
6. List Rosters
7. Update Roster
8. Query Parameters
9. Success Responses
10. Error Responses
11. Validation Rules
12. Business Rules
13. Future APIs
14. Version Scope
15. Change History

---

# 1. Overview

The Roster API manages roster records used for workforce planning.

A roster represents a shift schedule for a specific date and serves as the parent entity for employee assignments.

All APIs follow the standards defined in **API_Standards.md**.

---

# 2. Base URL

```text
/api/v1/rosters
```

---

# 3. Endpoints Summary

| Method | Endpoint            | Description   |
| ------ | ------------------- | ------------- |
| POST   | /rosters            | Create Roster |
| GET    | /rosters            | List Rosters  |
| GET    | /rosters/{rosterId} | Get Roster    |
| PUT    | /rosters/{rosterId} | Update Roster |

---

# 4. Create Roster

### Endpoint

```http
POST /rosters
```

### Purpose

Creates a new roster for a shift on a specific date.

### Success

* HTTP 201 Created

### Failure

* HTTP 404 Shift Not Found
* HTTP 409 Duplicate Roster
* HTTP 422 Validation Error

---

# 5. Get Roster

### Endpoint

```http
GET /rosters/{rosterId}
```

### Purpose

Returns roster details using the Business ID.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Roster Not Found

---

# 6. List Rosters

### Endpoint

```http
GET /rosters
```

### Purpose

Returns paginated roster records.

Supports searching, filtering and sorting.

### Success

* HTTP 200 OK

---

# 7. Update Roster

### Endpoint

```http
PUT /rosters/{rosterId}
```

### Purpose

Updates an existing roster.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Roster Not Found
* HTTP 422 Validation Error

---

# 8. Query Parameters

| Parameter   | Purpose          |
| ----------- | ---------------- |
| page        | Page Number      |
| page_size   | Records Per Page |
| search      | Search Roster    |
| sort_by     | Sort Field       |
| sort_order  | asc / desc       |
| shift_id    | Filter by Shift  |
| roster_date | Filter by Date   |
| status      | Filter by Status |

---

# 9. Success Responses

| Status | Meaning            |
| ------ | ------------------ |
| 200    | Request Successful |
| 201    | Roster Created     |

---

# 10. Error Responses

| Status | Meaning                   |
| ------ | ------------------------- |
| 400    | Bad Request               |
| 404    | Shift or Roster Not Found |
| 409    | Duplicate Roster          |
| 422    | Validation Error          |
| 500    | Internal Server Error     |

---

# 11. Validation Rules

Current validations

* Shift must exist.
* Duplicate roster for the same Shift and Date is not allowed.
* Mandatory request validation.
* Business ID generation.
* Roster existence validation during update.

---

# 12. Business Rules

| Rule ID | Description                                            |
| ------- | ------------------------------------------------------ |
| RST-001 | Business ID must be unique.                            |
| RST-002 | Only one roster may exist for the same Shift and Date. |
| RST-003 | Roster lifecycle must follow the defined status flow.  |

---

# 13. Future APIs

Planned

* Publish Roster
* Lock Roster
* Complete Roster
* Clone Roster
* Weekly Roster Generation
* Monthly Roster Generation
* Archive Roster

---

# 14. Version Scope

### Included in Version 1.0

* Endpoint Reference
* Status Codes
* Query Parameters
* Validation Rules
* Business Rules

### Planned for Version 1.1

* Request JSON Examples
* Response JSON Examples
* Error Payload Examples
* Curl Commands
* Postman Collection Reference
* Roster Lifecycle Diagram

---

# 15. Change History

| Version | Date       | Author          | Description                      |
| ------- | ---------- | --------------- | -------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Roster API documentation |
