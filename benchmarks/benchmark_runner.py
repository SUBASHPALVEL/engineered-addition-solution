from benchmarks.addition import benchmark_addition
from utils.async_logger import GLOBAL_LOGGER
import operations.addition


def run_all():
    sizes = [10_000, 100_000, 500_000]

    for s in sizes:
        GLOBAL_LOGGER.info(f"Starting benchmark for size={s}")

        result = benchmark_addition(s)

        print(
            f"Size={s} | Duration={result.duration_seconds:.6f}s | "
            f"Mode={result.mode} | Chunks={result.chunk_count} | "
            f"Elements={result.element_count} | Errors={result.error_count}"
        )

        GLOBAL_LOGGER.info(
            f"Benchmark complete size={s}, duration={result.duration_seconds:.6f}s"
        )


if __name__ == "__main__":
    run_all()
