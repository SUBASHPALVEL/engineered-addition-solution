import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from utils.decimal_config import DEFAULT_PRECISION
from decimal import getcontext
def _init_worker():
    getcontext().prec = DEFAULT_PRECISION


NUM_CORES = multiprocessing.cpu_count() or 2
GLOBAL_EXECUTOR = ProcessPoolExecutor(max_workers=NUM_CORES, initializer=_init_worker)
