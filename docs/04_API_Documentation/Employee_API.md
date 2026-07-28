Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* API_Standards.md
* ../07_Modules/Employee/Employee_Module.md

# Employee API

---

# Table of Contents

1. Overview
2. Base URL
3. Endpoints Summary
4. Create Employee
5. Get Employee
6. List Employees
7. Update Employee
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

The Employee API provides CRUD operations for employee master data.

All APIs follow the standards defined in **API_Standards.md**.

---

# 2. Base URL

```text
/api/v1/employees
```

---

# 3. Endpoints Summary

| Method | Endpoint                | Description                 |
| ------ | ----------------------- | --------------------------- |
| POST   | /employees              | Create Employee             |
| GET    | /employees              | List Employees              |
| GET    | /employees/{employeeId} | Get Employee by Business ID |
| PUT    | /employees/{employeeId} | Update Employee             |

---

# 4. Create Employee

### Endpoint

```http
POST /employees
```

### Purpose

Creates a new employee.

### Success

* HTTP 201 Created

### Failure

* HTTP 409 Duplicate Employee Code
* HTTP 422 Validation Error

---

# 5. Get Employee

### Endpoint

```http
GET /employees/{employeeId}
```

### Purpose

Returns a single employee using the Business ID.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Employee Not Found

---

# 6. List Employees

### Endpoint

```http
GET /employees
```

### Purpose

Returns paginated employee records.

Supports searching, filtering and sorting.

### Success

* HTTP 200 OK

---

# 7. Update Employee

### Endpoint

```http
PUT /employees/{employeeId}
```

### Purpose

Updates an existing employee.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Employee Not Found
* HTTP 422 Validation Error

---

# 8. Query Parameters

| Parameter  | Purpose                 |
| ---------- | ----------------------- |
| page       | Page Number             |
| page_size  | Records Per Page        |
| search     | Search Employee         |
| sort_by    | Sort Field              |
| sort_order | asc / desc              |
| department | Filter by Department    |
| active     | Filter Active Employees |
| is_manager | Filter Managers         |

---

# 9. Success Responses

Typical success status codes

| Status | Meaning            |
| ------ | ------------------ |
| 200    | Request Successful |
| 201    | Employee Created   |

---

# 10. Error Responses

Typical error status codes

| Status | Meaning                 |
| ------ | ----------------------- |
| 400    | Bad Request             |
| 404    | Employee Not Found      |
| 409    | Duplicate Employee Code |
| 422    | Validation Error        |
| 500    | Internal Server Error   |

---

# 11. Validation Rules

Current validations

* Employee Code must be unique.
* Mandatory fields are required.
* Business ID is generated automatically.
* Input schema validation is enforced.

---

# 12. Business Rules

| Rule ID | Description                                                       |
| ------- | ----------------------------------------------------------------- |
| EMP-001 | Business ID must be unique.                                       |
| EMP-002 | Employee Code must be unique.                                     |
| EMP-003 | Only active employees participate in future workforce operations. |

---

# 13. Future APIs

Planned

* DELETE Employee
* Bulk Upload Employees
* Employee History
* Department Transfer
* Employee Archive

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
* Sequence Diagram

---

# 15. Change History

| Version | Date       | Author          | Description                        |
| ------- | ---------- | --------------- | ---------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Employee API documentation |
