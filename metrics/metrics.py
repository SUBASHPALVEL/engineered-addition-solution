from prometheus_client import Summary, Counter, start_http_server

# Prometheus endpoint on 8000
start_http_server(8000)

OPERATION_DURATION = Summary(
    "operation_duration_seconds",
    "Execution time of operations",
    ["operation"]
)

OPERATION_REQUESTS = Counter(
    "operation_requests_total",
    "Total operation requests",
    ["operation"]
)

OPERATION_ERRORS = Counter(
    "operation_errors_total",
    "Total operation errors",
    ["operation"]
)

OPERATION_NUM_VALUES = Summary(
    "operation_num_values",
    "Number of values processed",
    ["operation"]
)

OPERATION_NUM_CHUNKS = Summary(
    "operation_num_chunks",
    "Number of chunks processed",
    ["operation"]
)
