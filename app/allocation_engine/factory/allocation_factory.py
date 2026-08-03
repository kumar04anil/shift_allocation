"""
Factory for Allocation Engine dependencies.
"""

from sqlalchemy.orm import Session

from app.allocation_engine.allocator import manager_allocator
from app.allocation_engine.builder.allocation_context_builder import (
    AllocationContextBuilder,
)
from app.allocation_engine.engine.allocation_engine import (
    AllocationEngine,
)
from app.allocation_engine.engine.allocation_engine_facade import (
    AllocationEngineFacade,
)

from app.allocation_engine.processor import allocation_processor
from app.allocation_engine.strategy.default_allocation_strategy import (
    DefaultAllocationStrategy,
)
from app.allocation_engine.validators.implementations.employee_validator import (
    EmployeeValidator,
)
from app.allocation_engine.validators.implementations.leave_validator import (
    LeaveValidator,
)
from app.allocation_engine.validators.implementations.roster_validator import (
    RosterValidator,
)
from app.allocation_engine.validators.implementations.shift_validator import (
    ShiftValidator,
)
from app.allocation_engine.validators.validation_pipeline import (
    ValidationPipeline,
)

from app.allocation_engine.repository.sql_allocation_repository import (
    SqlAllocationRepository,
)

from app.allocation_engine.processor.allocation_processor import (
    AllocationProcessor,
)

from app.allocation_engine.allocator.manager_allocator import (
    ManagerAllocator,
)

class AllocationFactory:
    """
    Creates Allocation Engine object graph.
    """

    @staticmethod
    def create(
        db: Session,
    ) -> AllocationEngineFacade:
        """
        Build Allocation Engine dependencies.
        """

        allocation_repository = SqlAllocationRepository(
            db=db,
        )

        context_builder = AllocationContextBuilder(
            repository=allocation_repository,
        )

        validation_pipeline = ValidationPipeline(
            validators=[
                EmployeeValidator(),
                ShiftValidator(),
                LeaveValidator(),
                RosterValidator(),
            ]
        )

        manager_allocator = ManagerAllocator()

        allocation_processor = AllocationProcessor(
            manager_allocator=manager_allocator,
        )

        allocation_strategy = DefaultAllocationStrategy(
            allocation_processor=allocation_processor,
        )

        allocation_engine = AllocationEngine(
            validation_pipeline=validation_pipeline,
            allocation_strategy=allocation_strategy,
        )

        return AllocationEngineFacade(
            context_builder=context_builder,
            allocation_engine=allocation_engine,
        )