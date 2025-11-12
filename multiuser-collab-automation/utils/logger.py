import logging
import sys

def get_logger(name="multiuser_logger"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Remove old handlers to prevent duplicates
    if logger.hasHandlers():
        logger.handlers.clear()

    # ✅ Force UTF-8 encoding for Windows consoles
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.INFO)
    handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
    handler.stream.reconfigure(encoding='utf-8')  # <<-- key line for Windows

    logger.addHandler(handler)
    return logger
