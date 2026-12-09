import logging 
import os
from logging.handlers import RotatingFileHandler
from from_root import from_root
from datetime import datetime


# Constants for logging configuration
LOG_DIR = "logs"
LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
MAX_LOG_FILE_SIZE = 5 * 1024 * 1024  # 10 MB
BACKUP_COUNT = 3 # Number of backup log files to keep

# Construct the log file path
log_dir_path = os.path.join(from_root(), LOG_DIR)
os.makedirs(log_dir_path, exist_ok=True)  # Create the log directory if it doesn't exist
log_file_path = os.path.join(log_dir_path, LOG_FILE)

def configure_logger():
    """
    Configures the logger with a rotating file handler and a specific format.
    """
    # Create a custom logger
    logger = logging.getLogger()
    logger.setLevel(level=logging.DEBUG)  # Set the logging level to DEBUG

    # Define Formatter
    formatter = logging.Formatter("[ %(asctime)s ] %(name)s - %(levelname)s - %(message)s")

    # File Handler with rotation
    file_handler = RotatingFileHandler(log_file_path, maxBytes=MAX_LOG_FILE_SIZE, backupCount=BACKUP_COUNT)
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.DEBUG)  # Set the file handler level to DEBUG

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.INFO)  # Set the console handler level to INFO

    # Add handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

# Configure the logger when the module is imported
configure_logger()