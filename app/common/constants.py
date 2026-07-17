EMPLOYEE_ID_PREFIX = "EMP"

DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100

DEFAULT_SORT_ORDER = "asc"

# Allowed employee sort fields.
# The repository maps these to SQLAlchemy columns.
EMPLOYEE_SORT_FIELDS = (
    "employee_name",
    "employee_code",
    "department",
    "designation",
    "date_of_joining",
)

SHIFT_SORT_FIELDS = {
    "shift_code",
    "shift_name",
    "start_time",
    "minimum_staff",
}

ROSTER_SORT_FIELDS = {
    "roster_date",
    "status",
    "version",
    "created_at",
    "updated_at",
}