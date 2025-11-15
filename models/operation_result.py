from dataclasses import dataclass
from decimal import Decimal
from typing import Optional, Dict


@dataclass
class OperationResult:
    value: Decimal
    element_count: int
    chunk_count: int
    error_count: int
    mode: str  # "parallel" or "sequential"
    duration_seconds: float
    extra: Optional[Dict] = None
