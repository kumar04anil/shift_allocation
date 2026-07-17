from datetime import date
from app.models.employee import Employee
from app.database.memory import employees
from app.repositories.employee_repository import employees

#Seed data for testing
def seed_employees():
    if employees:  # Prevent duplicate seeding on reload
        return

    departments = ["IT", "HR", "Finance", "Operations", "Admin"]
    designations = [
        "Software Engineer",
        "Senior Engineer",
        "Team Lead",
        "Manager",
        "Analyst"
    ]

    for i in range(1, 21):
        employees.append(
            Employee(
                employee_id=f"EMP{str(i).zfill(3)}",
                employee_code=f"E{1000 + i}",
                employee_name=f"Employee {i}",
                designation=designations[(i - 1) % len(designations)],
                department=departments[(i - 1) % len(departments)],
                date_of_joining=date(2024, ((i - 1) % 12) + 1, ((i - 1) % 28) + 1),
                is_manager=(i % 5 == 0),
                active=(i % 7 != 0)
            )
        )

seed_employees()