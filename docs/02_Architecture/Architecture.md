Version: 1.0
Last Updated: 2026-07-18
Owner: Anil Kumar Sara
Status: Approved

Related Documents

- 01_Project_Overview/README.md
- 03_Development_Guidelines/Coding_Standards.md
- 12_Architecture_Decisions/

# System Architecture

---

# 1. Purpose

This document defines the overall architecture of the Shift Allocation System.

It serves as the single source of truth for the application's design, responsibilities, and component interactions. All future modules must follow the architectural principles described in this document.

---

# 2. Architecture Style

The application follows a **Layered Architecture** with strict separation of responsibilities.

```text
                    Client
                       │
                       ▼
                FastAPI REST APIs
                       │
                       ▼
                 Service Layer
                       │
                       ▼
               Repository Layer
                       │
                       ▼
             SQLAlchemy ORM Models
                       │
                       ▼
                 PostgreSQL Database
```

Each layer communicates only with the layer directly below it.

---

# 3. Layer Responsibilities

## API Layer

Responsibilities:

* Expose REST endpoints
* Validate incoming requests
* Parse path/query parameters
* Invoke Service Layer
* Return HTTP responses

Rules:

* No business logic
* No SQL queries
* No database access

---

## Service Layer

Responsibilities:

* Business rules
* Workflow orchestration
* Validation
* Transaction management
* Calling repositories
* Calling external services (future)

Rules:

* No SQL
* No HTTP handling
* No response formatting

---

## Repository Layer

Responsibilities:

* Database operations
* CRUD
* Search
* Pagination
* Query optimization

Rules:

* No business logic
* No HTTP exceptions
* No request validation

---

## Model Layer

Responsibilities:

* SQLAlchemy ORM entities
* Database mapping
* Relationships
* Constraints

Rules:

* No business logic

---

## Schema Layer

Responsibilities:

* Request DTOs
* Response DTOs
* Validation models

Rules:

* No database access
* No business logic

---

## Mapper Layer

Responsibilities:

* Convert ORM Models to Response DTOs
* Convert request objects into domain entities when required

Rules:

* No repository calls
* No business logic

---

# 4. Current Module Architecture

```text
Employee
    API
      ↓
 Service
      ↓
 Repository
      ↓
 Database

Shift
    API
      ↓
 Service
      ↓
 Repository
      ↓
 Database

Roster
    API
      ↓
 Service
      ↓
 Repository
      ↓
 Database

Roster Assignment
    API
      ↓
 Service
      ↓
 Repository
      ↓
 Database

Leave
    API
      ↓
 Service
      ↓
 Repository
      ↓
 Database
```

Every module follows the same architecture.

---

# 5. Shared Components

The following components are shared across modules:

* BusinessIdService
* Common Utilities
* Base SQLAlchemy Model
* Database Session Management
* Mappers
* Validation Helpers

Planned shared components:

* LoggingService
* LoggingFactory
* BaseService
* BaseRepository

---

# 6. Design Principles

The project follows:

* SOLID Principles
* Separation of Concerns
* Single Responsibility Principle
* Dependency Injection through FastAPI
* Repository Pattern
* Service Pattern
* Mapper Pattern

Future modules will additionally use:

* Strategy Pattern
* Factory Pattern
* Facade Pattern
* Chain of Responsibility
* Context Object Pattern

---

# 7. Request Flow

Every API request follows the same lifecycle.

```text
Client Request
      │
      ▼
FastAPI Endpoint
      │
      ▼
Request Validation
      │
      ▼
Service Layer
      │
      ▼
Business Validation
      │
      ▼
Repository
      │
      ▼
Database
      │
      ▼
Repository
      │
      ▼
Service
      │
      ▼
Mapper
      │
      ▼
API Response
```

---

# 8. Error Handling

Validation errors are handled in the Service Layer.

Database exceptions are propagated from the Repository Layer and translated into appropriate HTTP responses by the Service Layer.

The API layer is responsible only for returning the response.

---

# 9. Business ID Architecture

All business entities use readable identifiers.

Business IDs are generated centrally through the BusinessIdService using the BusinessIdSequence table.

This ensures:

* Consistent format
* Sequential numbering
* Human-readable identifiers
* Easier operational support

---

# 10. Future Allocation Engine Architecture

The Allocation Engine will introduce dedicated architectural components.

```text
Allocation API
        │
        ▼
Allocation Service
        │
        ▼
Allocation Facade
        │
        ▼
Allocation Pipeline
        │
 ┌──────┼────────┐
 ▼      ▼        ▼
Validation Rotation Assignment
 │       │         │
 └───────┼─────────┘
         ▼
 Allocation Context
         ▼
 Repository Layer
```

This modular pipeline allows each business rule to be implemented independently while maintaining extensibility.

---

# 11. Logging Architecture (Planned)

Logging will be centralized through a LoggingService.

```text
Service Layer
      │
      ▼
LoggingService
      │
      ▼
LoggingFactory
      │
      ▼
Rotating File Handler
      │
      ▼
logs/
```

No application module should directly instantiate or configure loggers.

---

# 12. Architecture Guidelines

Every future module must follow these rules:

* Thin API layer
* Business logic only in Services
* Database access only through Repositories
* DTOs for all request/response payloads
* Mapping through Mappers
* Shared utilities for reusable logic
* Centralized logging
* Consistent package structure
* Single responsibility per class

Any deviation from these principles must be documented through an Architecture Decision Record (ADR).



## Change History

| Version | Date | Author | Description |
|---------|------------|-----------------|------------------------------|
| 1.0 | 2026-07-18 | Anil Kumar Sara | Initial document creation |
