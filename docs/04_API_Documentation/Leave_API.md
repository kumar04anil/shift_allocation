Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* API_Standards.md
* ../07_Modules/Leave/Leave_Module.md
* ../07_Modules/Employee/Employee_Module.md

# Leave API

---

# Table of Contents

1. Overview
2. Base URL
3. Endpoints Summary
4. Apply Leave
5. Approve Leave
6. Reject Leave
7. Get Leave
8. List Leave Requests
9. Query Parameters
10. Success Responses
11. Error Responses
12. Validation Rules
13. Business Rules
14. Leave Workflow
15. Future APIs
16. Version Scope
17. Change History

---

# 1. Overview

The Leave API manages employee leave requests and approvals.

It records employee unavailability and supplies leave information to downstream modules such as the Allocation Engine.

All APIs follow the standards defined in **API_Standards.md**.

---

# 2. Base URL

```text
/api/v1/leaves
```

---

# 3. Endpoints Summary

| Method | Endpoint                  | Description         |
| ------ | ------------------------- | ------------------- |
| POST   | /leaves                   | Apply Leave         |
| PUT    | /leaves/{leaveId}/approve | Approve Leave       |
| PUT    | /leaves/{leaveId}/reject  | Reject Leave        |
| GET    | /leaves                   | List Leave Requests |
| GET    | /leaves/{leaveId}         | Get Leave           |

---

# 4. Apply Leave

### Endpoint

```http
POST /leaves
```

### Purpose

Creates a leave request for an employee.

### Processing Sequence

1. Validate Employee.
2. Check duplicate leave request.
3. Generate Leave Business ID.
4. Save Leave Request.

### Success

* HTTP 201 Created

### Failure

* HTTP 404 Employee Not Found
* HTTP 409 Duplicate Leave Request
* HTTP 422 Validation Error

---

# 5. Approve Leave

### Endpoint

```http
PUT /leaves/{leaveId}/approve
```

### Purpose

Approves a pending leave request.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Leave Not Found
* HTTP 422 Invalid Status Transition

---

# 6. Reject Leave

### Endpoint

```http
PUT /leaves/{leaveId}/reject
```

### Purpose

Rejects a pending leave request.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Leave Not Found
* HTTP 422 Invalid Status Transition

---

# 7. Get Leave

### Endpoint

```http
GET /leaves/{leaveId}
```

### Purpose

Returns a leave request using the Business ID.

### Success

* HTTP 200 OK

### Failure

* HTTP 404 Leave Not Found

---

# 8. List Leave Requests

### Endpoint

```http
GET /leaves
```

### Purpose

Returns paginated leave requests.

Supports searching, filtering and sorting.

### Success

* HTTP 200 OK

---

# 9. Query Parameters

| Parameter   | Purpose                |
| ----------- | ---------------------- |
| page        | Page Number            |
| page_size   | Records Per Page       |
| search      | Search Leave Requests  |
| sort_by     | Sort Field             |
| sort_order  | asc / desc             |
| employee_id | Filter by Employee     |
| leave_type  | Filter by Leave Type   |
| status      | Filter by Leave Status |
| leave_date  | Filter by Leave Date   |

---

# 10. Success Responses

| Status | Meaning               |
| ------ | --------------------- |
| 200    | Request Successful    |
| 201    | Leave Request Created |

---

# 11. Error Responses

| Status | Meaning                           |
| ------ | --------------------------------- |
| 400    | Bad Request                       |
| 404    | Employee or Leave Not Found       |
| 409    | Duplicate Leave Request           |
| 422    | Validation Error / Invalid Status |
| 500    | Internal Server Error             |

---

# 12. Validation Rules

Current validations

* Employee must exist.
* Only one leave request is allowed per employee per date.
* Mandatory request validation.
* Leave Business ID is generated automatically.
* Status transitions must be valid.

---

# 13. Business Rules

| Rule ID | Description                                               |
| ------- | --------------------------------------------------------- |
| LEV-001 | Business ID must be unique.                               |
| LEV-002 | Only one leave request is allowed per employee per date.  |
| LEV-003 | Leave status follows Pending → Approved or Rejected.      |
| LEV-004 | Approved leave is considered during workforce allocation. |

---

# 14. Leave Workflow

Employee

↓

Apply Leave

↓

Employee Validation

↓

Duplicate Validation

↓

Business ID Generation

↓

Leave Saved

↓

Manager Approval / Rejection

↓

Leave Available for Allocation Engine

---

# 15. Future APIs

Planned

* Cancel Leave
* Update Leave
* Bulk Leave Approval
* Leave Calendar
* Leave Balance
* Leave History
* Auto Approval Rules

---

# 16. Version Scope

### Included in Version 1.0

* Endpoint Reference
* Validation Rules
* Leave Workflow
* Business Rules
* Query Parameters

### Planned for Version 1.1

* Request JSON Examples
* Response JSON Examples
* Error Payload Examples
* Curl Commands
* Postman Collection Reference
* Leave Lifecycle Diagram
* Allocation Engine Integration Flow

---

# 17. Change History

| Version | Date       | Author          | Description                     |
| ------- | ---------- | --------------- | ------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Leave API documentation |
