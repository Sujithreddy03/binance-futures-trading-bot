import logging
import os

LOG_FOLDER = "logs"
LOG_FILE = "trading_bot.log"

os.makedirs(LOG_FOLDER, exist_ok=True)

LOG_PATH = os.path.join(LOG_FOLDER, LOG_FILE)


def setup_logger():

    logger = logging.getLogger("TradingBot")

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_PATH)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger