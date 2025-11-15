from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Iterable
import time
import math

from utils.executor import GLOBAL_EXECUTOR
from utils.async_logger import GLOBAL_LOGGER
from utils.number_parser import NUMBER_PARSER
from metrics.metrics import (
    OPERATION_DURATION,
    OPERATION_REQUESTS,
    OPERATION_ERRORS,
    OPERATION_NUM_VALUES,
    OPERATION_NUM_CHUNKS,
)
from exceptions.invalid_number_error import InvalidNumberError
from exceptions.empty_input_error import EmptyInputError
from models.operation_result import OperationResult


MIN_PARALLEL_THRESHOLD = 1000  # shared heuristic


class OperationStrategy(ABC):
    """Automated pipeline for all operations."""

    # ------------ ABSTRACT METHODS -----------------
    @abstractmethod
    def execute_chunk(self, chunk):
        pass

    @abstractmethod
    def aggregate_chunks(self, results):
        pass
    # ------------------------------------------------

    def _chunked(self, iterable, chunk_size):
        """Lazy chunk generator."""
        chunk = []
        for item in iterable:
            chunk.append(item)
            if len(chunk) >= chunk_size:
                yield chunk
                chunk = []
        if chunk:
            yield chunk

    def validate(self, n: Decimal):
        """Common validation for all operations."""
        if n is None:
            raise InvalidNumberError("None is not a valid number")
        if n.is_nan() or n.is_infinite():
            raise InvalidNumberError(f"Invalid numeric value: {n}")

    def execute(self, numbers: Iterable, operation_name: str) -> OperationResult:

        OPERATION_REQUESTS.labels(operation=operation_name).inc()

        t0 = time.time()
        error_count = 0
        chunk_count = 0
        element_count = 0

        # Convert + validate
        try:
            parsed_iter = NUMBER_PARSER.parse_list(numbers)
            validated = []
            for n in parsed_iter:
                self.validate(n)
                validated.append(n)
        except Exception:
            OPERATION_ERRORS.labels(operation=operation_name).inc()
            raise

        if not validated:
            raise EmptyInputError("No values provided")

        element_count = len(validated)
        OPERATION_NUM_VALUES.labels(operation=operation_name).observe(element_count)

        chunk_size = max(1, MIN_PARALLEL_THRESHOLD)
        chunks = list(self._chunked(validated, chunk_size))
        chunk_count = len(chunks)
        OPERATION_NUM_CHUNKS.labels(operation=operation_name).observe(chunk_count)

        # parallel or sequential mode
        mode = "parallel" if element_count >= MIN_PARALLEL_THRESHOLD else "sequential"

        if mode == "sequential":
            results = [self.execute_chunk(c) for c in chunks]
        else:
            futures = [GLOBAL_EXECUTOR.submit(self.execute_chunk, c) for c in chunks]
            results = [f.result() for f in futures]

        value = self.aggregate_chunks(results)

        t1 = time.time()

        # Build result struct
        result = OperationResult(
            value=value,
            element_count=element_count,
            chunk_count=chunk_count,
            error_count=error_count,
            mode=mode,
            duration_seconds=t1 - t0,
        )

        OPERATION_DURATION.labels(operation=operation_name).observe(result.duration_seconds)

        GLOBAL_LOGGER.info(
            f"{operation_name} | mode={mode} | elements={element_count} | chunks={chunk_count}"
        )

        return result
