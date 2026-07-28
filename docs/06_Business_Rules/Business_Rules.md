Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

- 01_Project_Overview/README.md
- 03_Development_Guidelines/Coding_Standards.md
- 12_Architecture_Decisions/

# Business Rules

---

# 1. Purpose

This document defines the business rules governing the Shift Allocation System.

Business rules describe system behavior independently of implementation details and serve as the functional contract for developers, testers, and future enhancements.

---

# 2. Employee Rules

## EMP-001

Every employee must have a unique Business ID.

Format

```
ENG-000001
```

---

## EMP-002

Employee Code must be unique.

Duplicate employee creation is not permitted.

---

## EMP-003

Only active employees are eligible for future shift allocation.

---

# 3. Shift Rules

## SFT-001

Each shift has a unique Business ID.

Format

```
SFT-000001
```

---

## SFT-002

A shift is uniquely identified by:

* Shift Date
* Shift Name

Duplicate shifts for the same date are not allowed.

---

# 4. Roster Rules

## RST-001

Each roster has a unique Business ID.

Format

```
RST-000001
```

---

## RST-002

A roster is uniquely identified by:

* Shift
* Roster Date

Only one roster may exist for the same shift and date.

---

## RST-003

Roster status controls its lifecycle.

Current statuses:

* Draft
* Published
* Locked
* Completed

---

# 5. Roster Assignment Rules

## RAS-001

Each assignment has a unique Business ID.

Format

```
RAS-000001
```

---

## RAS-002

An employee cannot be assigned twice to the same roster.

Validation is enforced before assignment creation.

---

## RAS-003

Every assignment references:

* One Roster
* One Employee
* One Shift

---

## RAS-004

Assignment records may be marked as:

* Leave
* Week Off

without removing assignment history.

---

# 6. Leave Rules

## LEV-001

Each leave request has a unique Business ID.

Format

```
LEV-000001
```

---

## LEV-002

An employee may submit only one leave request for the same date.

---

## LEV-003

Leave approval status may be:

* Pending
* Approved
* Rejected

---

## LEV-004

Only existing employees may submit leave requests.

---

# 7. Business ID Rules

Business IDs are generated centrally using the BusinessIdSequence table.

Business IDs are sequential and human-readable.

UUIDs are intentionally not used for business-facing identifiers.

---

# 8. Validation Rules

The Service Layer is responsible for enforcing business validations.

Repositories must not contain business validation logic.

---

# 9. Planned Allocation Rules

The following rules are planned for implementation in the Allocation Engine.

These rules are documented for future development but are not yet enforced by the application.

* Employees rotate across shifts (A → B → C).
* Weekly shift rotation prevents repeated assignment to the same shift.
* Minimum staffing levels per shift must be maintained.
* One manager must be assigned to every shift.
* Week-off scheduling should avoid reducing staffing below minimum requirements.
* Approved leave requests must be considered during allocation.
* Replacement employees should be selected automatically when required.

---

# 10. Rule Identification

Every business rule uses a unique identifier.

Examples:

* EMP-001
* SFT-001
* RST-001
* RAS-001
* LEV-001

These identifiers should be referenced in future documentation, test cases, and defect reports.


## Change History

| Version | Date | Author | Description |
|---------|------------|-----------------|------------------------------|
| 1.0 | 2026-07-18 | Anil Kumar Sara | Initial document creation |