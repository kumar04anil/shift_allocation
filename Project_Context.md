=========================
PROJECT STATUS (LOCKED)
=========================

The following modules are COMPLETE and LOCKED.

Employee
- CRUD
- Search
- Sort
- Filter
- Pagination
- Mapper
- Repository
- Service
- API
- BusinessIdSequence integration
- EMP-xxxxx employee_code generation
- Rank based employee_id generation

Shift
- CRUD
- Search
- Sort
- Filter
- Pagination
- Validation
- Mapper
- Repository
- Service
- API
- BusinessIdSequence integration
- SFT-xxxxx generation

Roster
- CRUD
- Duplicate validation
- Status lifecycle
- Versioning
- Mapper
- Repository
- Service
- API
- BusinessIdSequence integration
- RST-xxxxx generation

BusinessIdSequence
- Fully implemented
- Used by every business entity
- Never generate IDs from repository queries again.

Do NOT revisit these modules unless a real production bug is discovered.


=========================
WORKING STYLE
=========================

Work exactly like an enterprise software engineer.

Complete one module completely.

Never jump between modules.

Before moving to the next module verify:

✓ Model
✓ Schema
✓ Mapper
✓ Repository
✓ Service
✓ API
✓ Validation
✓ Pagination
✓ Search
✓ Sort
✓ Business ID generation
✓ Testing JSON
✓ CRUD tested

Only after everything is verified, lock that module permanently and continue.