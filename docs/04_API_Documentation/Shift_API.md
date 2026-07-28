Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* API_Standards.md
* ../07_Modules/Shift/Shift_Module.md

# Shift API

---

# Table of Contents

1. Overview
2. Base URL
3. Endpoints Summary
4. Create Shift
5. Get Shift
6. List Shifts
7. Update Shift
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

The Shift API manages shift master records used throughout the Shift Allocation System.

All APIs follow the standards defined in **API_Standards.md**.

---

# 2. Base URL

```text
/api/v1/shifts
```

---

# 3. Endpoints Summary

| Method | Endpoint          | Description  |
| ------ | ----------------- | ------------ |
| POST   | /shifts           | Create Shift |
| GET    | /shifts           | List Shifts  |
| GET    | /shifts/{shiftId} | Get Shift    |
| PUT    | /shifts/{shiftId} | Update Shift |

---

# 4. Create Shift

### Endpoint

```http
POST /shifts
```

### Purpose

Creates a new shift.

### Success

* HTTP 201 Created

### Failure

* HTTP 409 Duplicate Shift
* HTTP 422 Validation Error

---

# 5. Get Shift

### Endpoint

```http
GET /shifts/{shiftId}
```

### Purpose

Returns a shift using its Business ID.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Shift Not Found

---

# 6. List Shifts

### Endpoint

```http
GET /shifts
```

### Purpose

Returns paginated shift records.

Supports searching, filtering and sorting.

### Success

* HTTP 200 OK

---

# 7. Update Shift

### Endpoint

```http
PUT /shifts/{shiftId}
```

### Purpose

Updates an existing shift.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Shift Not Found
* HTTP 422 Validation Error

---

# 8. Query Parameters

| Parameter  | Purpose          |
| ---------- | ---------------- |
| page       | Page Number      |
| page_size  | Records Per Page |
| search     | Search Shift     |
| sort_by    | Sort Field       |
| sort_order | asc / desc       |

---

# 9. Success Responses

| Status | Meaning            |
| ------ | ------------------ |
| 200    | Request Successful |
| 201    | Shift Created      |

---

# 10. Error Responses

| Status | Meaning               |
| ------ | --------------------- |
| 400    | Bad Request           |
| 404    | Shift Not Found       |
| 409    | Duplicate Shift       |
| 422    | Validation Error      |
| 500    | Internal Server Error |

---

# 11. Validation Rules

Current validations

* Duplicate Shift prevention.
* Mandatory request validation.
* Business ID generation.
* Shift existence validation.

---

# 12. Business Rules

| Rule ID | Description                                       |
| ------- | ------------------------------------------------- |
| SFT-001 | Business ID must be unique.                       |
| SFT-002 | Duplicate Shift for the same Date is not allowed. |

---

# 13. Future APIs

Planned

* Delete Shift
* Shift Calendar
* Shift Template
* Shift Clone
* Shift Archive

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

| Version | Date       | Author          | Description                     |
| ------- | ---------- | --------------- | ------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Shift API documentation |
