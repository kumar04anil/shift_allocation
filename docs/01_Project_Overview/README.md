Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

- 01_Project_Overview/README.md
- 03_Development_Guidelines/Coding_Standards.md
- 12_Architecture_Decisions/


# Shift Allocation System

---

# 1. Project Overview

The Shift Allocation System is an enterprise-grade workforce scheduling application designed to automate employee shift planning while ensuring business rules, staffing requirements, leave management, and roster validation are consistently enforced.

The application follows a modular, layered architecture built with FastAPI and PostgreSQL, making it scalable, maintainable, and easy to extend with future workforce management capabilities.

The objective is to eliminate manual roster preparation and provide a configurable allocation engine capable of generating reliable weekly shift schedules.

---

# 2. Objectives

* Automate weekly roster generation.
* Maintain balanced workforce distribution.
* Enforce business constraints during allocation.
* Support employee leave management.
* Maintain complete assignment history.
* Provide production-ready REST APIs.
* Support future AI-assisted allocation.
* Maintain enterprise coding standards.

---

# 3. Technology Stack

## Backend

* Python 3.12
* FastAPI
* SQLAlchemy ORM
* PostgreSQL

## API

* REST
* OpenAPI (Swagger)

## Database

* PostgreSQL

## ORM

* SQLAlchemy

## Dependency Management

* Virtual Environment (venv)

## Future

* React Dashboard
* Docker
* CI/CD Pipeline
* Kubernetes Deployment
* Redis
* JWT Authentication

---

# 4. Current Modules

| Module              | Status      |
| ------------------- | ----------- |
| Employee Management | ✅ Completed |
| Shift Management    | ✅ Completed |
| Roster Management   | ✅ Completed |
| Roster Assignment   | ✅ Completed |
| Leave Management    | ✅ Completed |
| Allocation Engine   | 🚧 Planned  |
| Attendance          | 📅 Planned  |
| Shift Swap          | 📅 Planned  |
| Notifications       | 📅 Planned  |
| Reports             | 📅 Planned  |

---

# 5. Core Features

* Employee CRUD
* Shift CRUD
* Weekly Roster Management
* Employee Shift Assignment
* Leave Management
* Business ID Generation
* Search
* Sorting
* Pagination
* Validation
* Enterprise Logging (planned)
* Auto Allocation Engine (planned)

---

# 6. System Architecture

The application follows a layered architecture.

```
Client

↓

REST API

↓

Service Layer

↓

Repository Layer

↓

PostgreSQL Database
```

Each layer has a single responsibility and follows SOLID principles.

---

# 7. Design Principles

The project follows:

* Layered Architecture
* SOLID Principles
* Repository Pattern
* Service Pattern
* Mapper Pattern
* Strategy Pattern (Allocation Engine)
* Chain of Responsibility (Allocation Engine)
* Facade Pattern (Allocation Engine)
* Factory Pattern (Allocation Engine)
* Context Object Pattern (Allocation Engine)

---

# 8. Business ID Framework

Every business entity uses a human-readable business identifier.

Examples:

Employee

```
ENG-000001
```

Manager

```
MGR-000001
```

Shift

```
SFT-000001
```

Roster

```
RST-000001
```

Roster Assignment

```
RAS-000001
```

Leave

```
LEV-000001
```

Business IDs are generated using a centralized BusinessIdSequence table and BusinessIdService.

UUIDs are intentionally not used for business-facing identifiers.

---

# 9. Coding Standards

The project follows these development rules:

* Thin API layer
* Business logic only in Services
* Database logic only in Repositories
* DTOs through Schemas
* Entity mapping through Mappers
* Business validation in Services
* No duplicated business logic
* Production-oriented code structure

---

# 10. Documentation

Project documentation is organized under the `docs/` directory.

Documentation includes:

* Architecture
* Module Guides
* API Reference
* Database Design
* Business Rules
* Logging
* Deployment
* Testing
* Troubleshooting
* Architecture Decision Records (ADR)

---

# 11. Future Roadmap

Planned enhancements include:

* Allocation Engine
* Attendance Management
* Shift Swap Workflow
* Holiday Calendar
* Notification Service
* Reporting Dashboard
* Analytics
* AI-assisted Shift Optimization
* Mobile Application
* Multi-location Workforce Support

---

# 12. Project Vision

The long-term vision is to evolve this project into a complete Workforce Management System capable of supporting enterprise-scale employee scheduling, leave planning, workforce optimization, and operational analytics while maintaining clean architecture and production-quality engineering practices.



## Change History

| Version | Date | Author | Description |
|---------|------------|-----------------|------------------------------|
| 1.0 | 2026-07-18 | Anil Kumar Sara | Initial document creation |