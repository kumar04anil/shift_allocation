class AllocationEngineException(Exception):
    """
    Base exception for the Allocation Engine.

    All engine-specific exceptions should inherit from this class.
    """

    def __init__(
        self,
        message: str,
        error_code: str | None = None,
        details: dict | None = None,
    ):
    __str__()