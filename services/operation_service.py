from typing import Iterable
from operations.base import OperationStrategy


class OperationService:
    """Thin service wrapper."""

    def __init__(self, strategy: OperationStrategy):
        self._strategy = strategy

    def calculate(self, numbers: Iterable, operation_name: str):
        return self._strategy.execute(numbers, operation_name)
