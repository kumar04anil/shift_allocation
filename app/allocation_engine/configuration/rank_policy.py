"""
Rank capability policy.
"""

from app.enums.employee_rank import EmployeeRank


RANK_POLICY = {

    EmployeeRank.TRAINEE: {
        "priority": 10,
        "can_be_manager": False,
        "can_be_shift_incharge": False,
    },

    EmployeeRank.JUNIOR_ENGINEER: {
        "priority": 20,
        "can_be_manager": False,
        "can_be_shift_incharge": False,
    },

    EmployeeRank.ENGINEER: {
        "priority": 30,
        "can_be_manager": False,
        "can_be_shift_incharge": False,
    },

    EmployeeRank.SENIOR_ENGINEER: {
        "priority": 40,
        "can_be_manager": False,
        "can_be_shift_incharge": False,
    },

    EmployeeRank.TEAM_LEAD: {
        "priority": 50,
        "can_be_manager": False,
        "can_be_shift_incharge": True,
    },

    EmployeeRank.ASSISTANT_MANAGER: {
        "priority": 60,
        "can_be_manager": False,
        "can_be_shift_incharge": True,
    },

    EmployeeRank.MANAGER: {
        "priority": 70,
        "can_be_manager": True,
        "can_be_shift_incharge": False,
    },

    EmployeeRank.SENIOR_MANAGER: {
        "priority": 80,
        "can_be_manager": True,
        "can_be_shift_incharge": False,
    },

    EmployeeRank.GENERAL_MANAGER: {
        "priority": 90,
        "can_be_manager": True,
        "can_be_shift_incharge": False,
    },
}