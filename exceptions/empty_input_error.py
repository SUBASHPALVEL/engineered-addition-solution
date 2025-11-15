from exceptions.operation_error import OperationError


class EmptyInputError(OperationError):
    """Raised when the input iterable is empty."""
    pass
