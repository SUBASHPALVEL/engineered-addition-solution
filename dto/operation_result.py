
from pydantic import BaseModel


class OperationResultDTO(BaseModel):
    operation: str
    value: str
    duration_seconds: float
    mode: str
    elements: int
    chunk_count: int
    error_count: int

    @classmethod
    def from_model(cls, domain_result, operation: str) -> "OperationResultDTO":
        return cls(
            operation=operation,
            value=str(domain_result.value),
            duration_seconds=domain_result.duration_seconds,
            mode=domain_result.mode,
            elements=domain_result.element_count,
            chunk_count=domain_result.chunk_count,
            error_count=domain_result.error_count
        )
