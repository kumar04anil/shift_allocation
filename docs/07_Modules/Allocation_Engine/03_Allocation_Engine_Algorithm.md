Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* 00_Allocation_Engine_Blueprint.md
* 01_Allocation_Engine_Overview.md
* 02_Allocation_Engine_Architecture.md
* ../../06_Business_Rules/Business_Rules.md

# Allocation Engine Algorithm

---

# Table of Contents

1. Purpose
2. Execution Principles
3. Algorithm Overview
4. Allocation Stages
5. Hard Rule Processing
6. Soft Rule Processing
7. Conflict Resolution
8. Final Validation
9. Result Generation
10. Algorithm Flow
11. Complexity
12. Future Improvements
13. Version Scope
14. Change History

---

# 1. Purpose

The Allocation Algorithm defines the exact execution sequence used to generate a valid roster.

The algorithm is deterministic, meaning identical input always produces identical output.

---

# 2. Execution Principles

The engine always follows these principles:

* Validate before Allocate
* Hard Rules first
* Soft Rules second
* Optimize last
* Persist only after successful validation
* Never generate partial allocations

---

# 3. Algorithm Overview

The Allocation Engine executes the following stages in order.

```
Load Data

↓

Validate Input

↓

Build Allocation Context

↓

Apply Hard Rules

↓

Generate Candidate Employees

↓

Allocate Employees

↓

Optimize Allocation

↓

Resolve Conflicts

↓

Final Validation

↓

Persist Results

↓

Generate Summary
```

---

# 4. Allocation Stages

## Stage 1

Load

* Employees
* Shifts
* Rosters
* Existing Assignments
* Leave Records
* Configuration

---

## Stage 2

Validate

Reject allocation immediately if:

* Roster missing
* Shift missing
* Employee master invalid
* Configuration missing

---

## Stage 3

Build Allocation Context

Prepare in-memory collections.

Examples

Available Employees

Leave Employees

Managers

Shift Incharges

Week-Off Employees

Existing Assignments

No database updates occur during this stage.

---

# 5. Hard Rule Processing

Hard Rules are mandatory.

Execution Order

## Rule 1

Exclude inactive employees.

↓

## Rule 2

Exclude employees on approved leave.

↓

## Rule 3

Exclude employees on weekly off.

↓

## Rule 4

Exclude employees already assigned for the same day.

↓

## Rule 5

Ensure required manager availability.

↓

## Rule 6

Ensure required Shift Incharge availability.

↓

## Rule 7

Verify minimum staffing requirement.

If any Hard Rule fails, allocation stops.

---

# 6. Soft Rule Processing

Soft Rules improve allocation quality.

Priority

1. Fair Shift Rotation
2. Equal Workload Distribution
3. Minimize Consecutive Same Shift
4. Reduce Consecutive Working Days
5. Preserve Employee Preferences (future)

Soft Rules never override Hard Rules.

---

# 7. Conflict Resolution

Typical conflicts

* Manager unavailable
* Multiple employees eligible
* Minimum staffing shortage
* Duplicate assignment attempt
* Leave approved after allocation

Resolution order

Mandatory Rule

↓

Business Priority

↓

Seniority

↓

Rotation Balance

↓

Employee ID

The final tie-breaker is Employee ID to guarantee deterministic output.

---

# 8. Final Validation

Before saving, verify:

* No duplicate assignments
* One employee per shift per day
* Minimum staffing satisfied
* Manager assigned
* Shift Incharge assigned
* Leave respected
* Week-Off respected
* No orphan assignments

If any validation fails, rollback the allocation.

---

# 9. Result Generation

Generate

* Final Assignments
* Conflict Report
* Validation Report
* Allocation Statistics
* Execution Time

Persist results only after successful validation.

---

# 10. Algorithm Flow

```
Start

↓

Load Data

↓

Validate

↓

Build Context

↓

Hard Rules

↓

Candidate Selection

↓

Employee Allocation

↓

Soft Rule Optimization

↓

Conflict Resolution

↓

Final Validation

↓

Persist

↓

Finish
```

---

# 11. Complexity

Primary processing complexity

* Employee filtering
* Rule evaluation
* Candidate selection
* Assignment generation

Future optimizations may reduce execution time through indexing, caching and parallel processing where appropriate.

---

# 12. Future Improvements

Version 2.0

* Skill Matching
* AI Recommendation
* Overtime Optimization
* Holiday Awareness
* Department Constraints
* Multi-Site Scheduling
* Predictive Allocation

---

# 13. Version Scope

### Included in Version 1.0

* Execution Sequence
* Hard Rules
* Soft Rules
* Conflict Resolution
* Final Validation

### Planned for Version 1.1

* Weighted Scoring Model
* Rotation Matrix
* Candidate Ranking Formula
* Rule Priority Configuration
* Parallel Rule Evaluation

---

# 14. Change History

| Version | Date       | Author          | Description                  |
| ------- | ---------- | --------------- | ---------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Allocation Algorithm |
