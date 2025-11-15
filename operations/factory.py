from typing import Dict, Type
from operations.base import OperationStrategy


class OperationFactory:
    _registry: Dict[str, Type[OperationStrategy]] = {}

    @classmethod
    def register(cls, name: str):
        def decorator(strategy_cls: Type[OperationStrategy]):
            cls._registry[name.lower()] = strategy_cls
            return strategy_cls
        return decorator

    @classmethod
    def create(cls, name: str) -> OperationStrategy:
        name = name.lower()
        if name not in cls._registry:
            raise ValueError(f"Unknown operation: {name}")
        return cls._registry[name]()
