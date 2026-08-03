"""
Policy helper service.
"""

from app.allocation_engine.configuration.rank_policy import RANK_POLICY
from app.enums.employee_rank import EmployeeRank


class PolicyService:
    """
    Central access point for allocation policies.
    """

    @staticmethod
    def get_policy(rank: EmployeeRank) -> dict:
        return RANK_POLICY.get(rank, {})

    @staticmethod
    def can_be_manager(rank: EmployeeRank) -> bool:
        return PolicyService.get_policy(rank).get(
            "can_be_manager",
            False,
        )

    @staticmethod
    def can_be_shift_incharge(rank: EmployeeRank) -> bool:
        return PolicyService.get_policy(rank).get(
            "can_be_shift_incharge",
            False,
        )

    @staticmethod
    def allocation_priority(rank: EmployeeRank) -> int:
        return PolicyService.get_policy(rank).get(
            "priority",
            0,
        )