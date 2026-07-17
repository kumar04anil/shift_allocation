from enum import Enum


class EmployeeRank(str, Enum):
    TRAINEE = "TRN"
    JUNIOR_ENGINEER = "JEN"
    ENGINEER = "ENG"
    SENIOR_ENGINEER = "SEN"
    TEAM_LEAD = "TLD"
    ASSISTANT_MANAGER = "ASM"
    MANAGER = "MGR"
    SENIOR_MANAGER = "SMG"
    GENERAL_MANAGER = "GMG"