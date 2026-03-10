"""Common utility helpers."""

from loguru import logger


def setup_logging() -> None:
    """Configure baseline logging behavior for scripts."""
    logger.remove()
    logger.add(lambda message: print(message, end=""))
