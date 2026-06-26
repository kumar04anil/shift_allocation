########Development roadmap#####
Here's the order I'd follow from here:
Phase 1 – Foundation
✅ Employee CRUD
✅ Search
✅ Pagination
⏳ Sorting
⏳ Repository layer
Phase 2 – Master Data
Shift Master
Weekly Off Master
Leave Types
Phase 3 – Operations
Roster Generation
Roster Update
Shift Assignment
Attendance Integration
Phase 4 – Intelligence
Auto Shift Optimizer
Fairness Engine
Rotation Engine
Phase 5 – Dashboard
Current Shift
Next Shift
Replacement Suggestions
Shortage Detection
Handover Dashboard


# Implementation of searching, Filtiring, Pagination
Get Employees
      ↓
Search
      ↓
Filter
      ↓
Validate Sort Field
      ↓
Validate Sort Order
      ↓
Sort
      ↓
Pagination
      ↓
Map Response

#To run application
uvicorn app.main:app --reload --port 8000
#To kill applicationctrl+c