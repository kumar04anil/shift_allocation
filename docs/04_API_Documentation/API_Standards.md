Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* 02_Architecture/Architecture.md
* 03_Development_Guidelines/Development_Standards.md
* 05_Database/Database_Design.md

# API Standards

---

# Table of Contents

1. Purpose
2. REST API Principles
3. URL Naming Standards
4. HTTP Methods
5. Request Standards
6. Response Standards
7. HTTP Status Codes
8. Error Response Format
9. Pagination Standard
10. Search Standard
11. Sorting Standard
12. Filtering Standard
13. Validation Standard
14. Business ID Standard
15. Versioning Strategy
16. Security Guidelines
17. Logging Guidelines
18. Future Enhancements
19. Version Scope
20. Change History

---

# 1. Purpose

This document defines the API development standards for the Shift Allocation System.

Every API implemented in this project must follow these standards to ensure consistency, maintainability and predictable behavior.

---

# 2. REST API Principles

The project follows RESTful API design.

General principles:

* Resource-oriented URLs
* Stateless communication
* JSON request and response
* Standard HTTP methods
* Standard HTTP status codes
* Consistent response structure

---

# 3. URL Naming Standards

Rules

* Use nouns instead of verbs.
* Use lowercase URLs.
* Use hyphens only when required.
* Do not expose database identifiers.
* Use Business IDs in URLs.

Examples

```text
/employees
/employees/{employeeId}

/shifts
/shifts/{shiftId}

/rosters
/rosters/{rosterId}

/roster-assignments
/leaves
```

---

# 4. HTTP Methods

| Method | Usage                    |
| ------ | ------------------------ |
| GET    | Retrieve Resource        |
| POST   | Create Resource          |
| PUT    | Update Existing Resource |
| DELETE | Reserved for Future Use  |

---

# 5. Request Standards

Requests must

* Use JSON
* Contain required fields
* Pass schema validation
* Avoid unknown properties

Request validation is performed using Pydantic models.

---

# 6. Response Standards

Successful responses should return:

* Requested resource
* Business IDs
* Metadata where applicable

List APIs should return:

* Page
* Page Size
* Total Records
* Total Pages
* Data Collection

---

# 7. HTTP Status Codes

| Code | Meaning                                  |
| ---- | ---------------------------------------- |
| 200  | Success                                  |
| 201  | Resource Created                         |
| 204  | Successful Request with No Response Body |
| 400  | Bad Request                              |
| 404  | Resource Not Found                       |
| 409  | Duplicate Resource / Business Conflict   |
| 422  | Validation Failure                       |
| 500  | Internal Server Error                    |

---

# 8. Error Response Format

Errors should provide meaningful messages without exposing internal implementation details.

Typical fields include

* HTTP Status
* Error Message
* Validation Details (when applicable)

---

# 9. Pagination Standard

List APIs must support pagination.

Response should include

* Page
* Page Size
* Total Records
* Total Pages
* Items

Pagination logic is implemented using the shared common pagination utility.

---

# 10. Search Standard

Search operations

* Execute at database level
* Support configurable searchable fields
* Be case-insensitive where applicable

---

# 11. Sorting Standard

Sorting rules

* Configurable allowed fields
* Ascending
* Descending
* Invalid sort fields are rejected

Sorting is implemented using the common sorting utility.

---

# 12. Filtering Standard

Filtering

* Executed in SQL
* Supports optional parameters
* Multiple filters may be combined

Filtering is implemented using the common filtering utility.

---

# 13. Validation Standard

Validation layers

1. Request Validation
2. Business Validation
3. Repository Validation
4. Database Constraint Validation

Business rules belong only in the Service Layer.

---

# 14. Business ID Standard

Business IDs are generated using BusinessIdService.

Examples

* ENG-000001
* SFT-000001
* RST-000001
* RAS-000001
* LEV-000001

Business IDs are immutable.

---

# 15. Versioning Strategy

Current Version

Version 1 APIs

Future versions may introduce URI or header-based versioning if required.

---

# 16. Security Guidelines

Current

* Input validation
* Business validation

Future

* JWT Authentication
* Role-Based Access Control
* OAuth2 Integration
* API Rate Limiting
* Audit Logging

---

# 17. Logging Guidelines

API logs should capture

* Incoming Request
* Business ID
* Processing Time
* Validation Failures
* Exceptions

Sensitive information must never be logged.

---

# 18. Future Enhancements

* API Versioning
* OpenAPI Examples
* Idempotency Keys
* Request Correlation IDs
* Distributed Tracing
* API Gateway Policies

---

# 19. Version Scope

Included in Version 1.0

* API Design Standards
* URL Standards
* Response Standards
* Validation Standards
* Business ID Standards

Planned for Version 1.1

* Example Requests
* Example Responses
* API Naming Matrix
* Error Catalogue
* Version Migration Strategy

---

# 20. Change History

| Version | Date       | Author          | Description                         |
| ------- | ---------- | --------------- | ----------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial API standards documentation |