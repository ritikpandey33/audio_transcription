import logging
import sys
from config.settings import settings

def setup_logger():
    """
    Configures and returns a logger with a specified format and level.
    """
    logger = logging.getLogger("TranscriptionModule")
    logger.setLevel(settings.LOG_LEVEL)

    # Prevent duplicate handlers if the function is called multiple times
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

# Instantiate the logger
logger = setup_logger()
