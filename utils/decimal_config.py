from decimal import getcontext

DEFAULT_PRECISION = 100
getcontext().prec = DEFAULT_PRECISION


def set_precision(p: int) -> None:
    """Update global decimal precision."""
    getcontext().prec = p


def get_precision() -> int:
    """Return current decimal precision."""
    return getcontext().prec
