Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* 00_Allocation_Engine_Blueprint.md
* 01_Allocation_Engine_Overview.md
* 02_Allocation_Engine_Architecture.md
* 03_Allocation_Engine_Algorithm.md
* 04_Allocation_Engine_Class_Design.md

# Allocation Engine Sequence Flow

---

# Table of Contents

1. Purpose
2. Actors
3. Execution Sequence
4. Detailed Processing Flow
5. Validation Flow
6. Rule Engine Flow
7. Allocation Flow
8. Persistence Flow
9. Logging Flow
10. Exception Flow
11. Completion Flow
12. Version Scope
13. Change History

---

# 1. Purpose

This document defines the runtime execution flow of the Allocation Engine.

It explains how every component collaborates from the initial API request until the final allocation is stored.

---

# 2. Actors

Primary actors

* Client
* Allocation API
* Allocation Service
* Allocation Engine
* Validators
* Rule Engine
* Allocation Strategy
* Conflict Resolver
* Repository Layer
* PostgreSQL
* Logging Service

---

# 3. Execution Sequence

```text
Client

↓

Allocation API

↓

Allocation Service

↓

Allocation Engine

↓

Load Context

↓

Validators

↓

Rule Engine

↓

Allocation Strategy

↓

Conflict Resolver

↓

Result Builder

↓

Repository

↓

Database

↓

Response
```

---

# 4. Detailed Processing Flow

Step 1

Receive allocation request.

↓

Step 2

Validate request.

↓

Step 3

Load all required master data.

↓

Step 4

Build Allocation Context.

↓

Step 5

Execute validators.

↓

Step 6

Execute business rules.

↓

Step 7

Generate candidate employees.

↓

Step 8

Allocate employees.

↓

Step 9

Resolve conflicts.

↓

Step 10

Perform final validation.

↓

Step 11

Persist assignments.

↓

Step 12

Generate allocation summary.

↓

Step 13

Return response.

---

# 5. Validation Flow

Validation order

* Request Validation

↓

Context Builder Validation

↓

Employee Validation

↓

Shift Validation

↓

Leave Validation

↓

Roster Validation

↓

Existing Assignment Validation (future)

↓

Final Validation Summary

Validation failures stop execution immediately.

---

# 6. Rule Engine Flow

Rules execute sequentially.

```text
Eligibility Rules

↓

Manager Allocation

↓

Shift Incharge Allocation

↓

Employee Allocation

↓

Week-Off Allocation

↓

Leave Adjustment

↓

Rotation Verification

↓

Minimum Staffing Verification

↓

Conflict Resolution
```

Every rule returns either:

* PASS
* FAIL

---

# 7. Allocation Flow

Load Eligible Employees

↓

Manager Allocation

↓

Shift Incharge Allocation

↓

Employee Allocation

↓

Week-Off Adjustment

↓

Leave Replacement

↓

Conflict Detection

↓

Conflict Resolution

↓

Assignment Builder

↓

Allocation Result

The strategy never bypasses mandatory rules.

---

# 8. Persistence Flow

Only after successful validation:

```text
Open Transaction

↓

Save Assignments

↓

Update Statistics

↓

Commit

↓

Return Result
```

If any failure occurs:

```text
Rollback Transaction

↓

Log Failure

↓

Return Error

Build RosterAssignment entities

↓

Open Transaction

↓

Save Assignments

↓

Update Roster Status

↓

Commit
```

---

# 9. Logging Flow

Log events

* Allocation Started
* Context Loaded
* Validation Completed
* Rule Execution Started
* Rule Execution Completed
* Conflict Detected
* Conflict Resolved
* Persistence Started
* Persistence Completed
* Allocation Completed
* Execution Duration
* Validation Failed
* Allocation Failed
* Transaction Rollback
* Allocation Summary

Sensitive employee information must not be written to logs.

---

# 10. Exception Flow

Possible exceptions

* Invalid Request
* Missing Configuration
* Validation Failure
* Business Rule Violation
* Database Failure
* Unexpected System Error

Each exception is:

* Logged
* Categorized
* Returned as a structured API response

---

# 11. Completion Flow

Successful execution returns:

* Allocation Result
* Assignment Count
* Conflict Count
* Validation Summary
* Processing Time
* Success Status

---

# 12. Version Scope

### Included in Version 1.0

* End-to-End Runtime Flow
* Validation Sequence
* Rule Execution
* Persistence Sequence
* Logging Flow
* Exception Flow

### Planned for Version 1.1

* UML Sequence Diagram
* Timing Diagram
* Async Execution Flow
* Parallel Rule Execution
* Retry Strategy
* Event Publishing Flow

---

# 13. Change History

| Version | Date       | Author          | Description                             |
| ------- | ---------- | --------------- | --------------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Allocation Engine Sequence Flow |
