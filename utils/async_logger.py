import logging
import multiprocessing
from logging.handlers import QueueHandler, QueueListener


class AsyncLogger:
    """Multiprocess-safe queue-based logger (singleton)."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_singleton()
        return cls._instance

    def _init_singleton(self):
        self._queue = multiprocessing.Queue(-1)
        queue_handler = QueueHandler(self._queue)

        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        ))

        self._listener = QueueListener(self._queue, handler)
        self._listener.start()

        self.logger = logging.getLogger("engineered_addition")
        self.logger.setLevel(logging.INFO)

        if not any(isinstance(h, QueueHandler) for h in self.logger.handlers):
            self.logger.addHandler(queue_handler)

    def info(self, msg: str) -> None:
        self.logger.info(msg)

    def error(self, msg: str) -> None:
        self.logger.error(msg)

    def stop(self):
        self._listener.stop()


GLOBAL_LOGGER = AsyncLogger()
