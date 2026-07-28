Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

* 00_Allocation_Engine_Blueprint.md
* 01_Allocation_Engine_Overview.md
* 02_Allocation_Engine_Architecture.md
* 03_Allocation_Engine_Algorithm.md

# Allocation Engine Class Design

---

# Table of Contents

1. Purpose
2. Design Goals
3. Package Structure
4. Core Classes
5. Context Objects
6. Strategy Classes
7. Rule Engine
8. Validators
9. Builder Classes
10. Result Objects
11. Class Relationships
12. Dependency Flow
13. Future Extension
14. Version Scope
15. Change History

---

# 1. Purpose

Defines every class that participates in the Allocation Engine.

No business logic should exist outside these responsibilities.

---

# 2. Design Goals

The design aims for:

* High Cohesion
* Low Coupling
* Single Responsibility
* Open for Extension
* Easy Unit Testing

---

# 3. Package Structure

```text
allocation_engine/

├── engine/
├── context/
├── strategy/
├── rules/
├── validators/
├── builder/
├── result/
├── configuration/
├── exception/
└── util/
```

---

# 4. Core Classes

## AllocationEngine

Responsibilities

* Execute allocation
* Coordinate pipeline
* Delegate work
* Return final result

---

## AllocationService

Responsibilities

* Entry point from API
* Build engine request
* Persist final allocation
* Logging

---

## AllocationContext

Responsibilities

* Hold all runtime data
* Avoid repeated database calls
* Share data across engine components

---

# 5. Context Objects

## EmployeeContext

Contains

* Employee
* Leave
* Week Off
* Existing Assignment

---

## ShiftContext

Contains

* Shift
* Capacity
* Manager Requirement
* Shift Incharge Requirement

---

## RosterContext

Contains

* Roster
* Date
* Status

---

## AllocationContext

Contains

* Employees
* Shifts
* Rosters
* Assignments
* Configuration
* Statistics

---

# 6. Strategy Classes

## AllocationStrategy

Interface

Purpose

Defines allocation contract.

---

## DefaultAllocationStrategy

Responsibilities

Current scheduling algorithm.

---

## FairRotationStrategy

Future

Equal shift distribution.

---

## SkillBasedStrategy

Future

Skill-aware scheduling.

---

## AIAllocationStrategy

Future

Machine-learning based allocation.

---

# 7. Rule Engine

## AllocationRule

Interface

Methods

* validate()
* execute()

---

Concrete Rules

* ActiveEmployeeRule
* LeaveRule
* WeekOffRule
* DuplicateAssignmentRule
* ManagerRule
* ShiftInchargeRule
* MinimumStaffRule
* RotationRule

Every rule remains independent.

---

# 8. Validators

Validators execute before allocation.

Classes

* EmployeeValidator
* ShiftValidator
* RosterValidator
* ConfigurationValidator
* AssignmentValidator

Responsibilities

Only validation.

No allocation logic.

---

# 9. Builder Classes

## AllocationResultBuilder

Creates

* Allocation Summary
* Statistics
* Validation Report
* Conflict Report

---

# 10. Result Objects

## AllocationResult

Contains

* Assignments
* Statistics
* Validation Report
* Conflict Report

---

## ValidationResult

Contains

* Passed
* Failed Rules
* Messages

---

## ConflictReport

Contains

* Conflicts
* Resolution
* Remaining Issues

---

# 11. Class Relationships

```text
AllocationService

↓

AllocationEngine

↓

AllocationContext

↓

Validators

↓

Rule Engine

↓

Allocation Strategy

↓

Result Builder

↓

AllocationResult
```

---

# 12. Dependency Flow

```text
API

↓

Service

↓

Engine

↓

Context

↓

Rules

↓

Strategy

↓

Builder

↓

Repository

↓

Database
```

Dependencies always flow downward.

Lower layers never depend on upper layers.

---

# 13. Future Extension

The design supports:

* Additional strategies
* New business rules
* Multiple allocation algorithms
* Multiple optimization engines
* Department-specific scheduling
* Multi-location scheduling

No modification to existing engine classes should be required when adding these extensions.

---

# 14. Version Scope

### Included in Version 1.0

* Core Classes
* Context Objects
* Strategy Classes
* Validators
* Rule Engine
* Result Objects

### Planned for Version 1.1

* UML Class Diagram
* Interface Definitions
* Sequence Diagram
* Dependency Injection Examples
* Configuration Examples

---

# 15. Change History

| Version | Date       | Author          | Description                            |
| ------- | ---------- | --------------- | -------------------------------------- |
| 1.0     | 2026-07-18 | Anil Kumar Sara | Initial Allocation Engine Class Design |
