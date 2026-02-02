"""
Centralized logging configuration for the application
Provides both file and console logging with rotating file handler
"""

import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler
from datetime import datetime
import colorlog

# Create logs directory if it doesn't exist
LOGS_DIR = Path("logs")
LOGS_DIR.mkdir(exist_ok=True)

# Log file path with timestamp
LOG_FILE = LOGS_DIR / f"app_{datetime.now().strftime('%Y%m%d')}.log"

# Define log format
DETAILED_FORMAT = (
    "%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s"
)
SIMPLE_FORMAT = "%(asctime)s | %(levelname)-8s | %(message)s"

# Color format for console
CONSOLE_FORMAT = (
    "%(log_color)s%(asctime)s | %(levelname)-8s | %(name)s | %(message)s%(reset)s"
)


def setup_logger(
        name: str,
        level: int = logging.INFO,
        log_to_file: bool = True,
        log_to_console: bool = True
) -> logging.Logger:
    """
    Setup and configure logger with file and console handlers

    Args:
        name: Logger name (usually __name__ of the module)
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_to_file: Whether to log to file
        log_to_console: Whether to log to console

    Returns:
        Configured logger instance
    """

    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    # File Handler - Rotating (max 10MB, keep 5 backup files)
    if log_to_file:
        file_handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=10 * 1024 * 1024,  # 10 MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)  # Log everything to file
        file_formatter = logging.Formatter(DETAILED_FORMAT)
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

    # Console Handler - Colored output
    if log_to_console:
        console_handler = colorlog.StreamHandler(sys.stdout)
        console_handler.setLevel(level)

        console_formatter = colorlog.ColoredFormatter(
            CONSOLE_FORMAT,
            datefmt='%Y-%m-%d %H:%M:%S',
            reset=True,
            log_colors={
                'DEBUG': 'cyan',
                'INFO': 'green',
                'WARNING': 'yellow',
                'ERROR': 'red',
                'CRITICAL': 'red,bg_white',
            }
        )
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)

    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Get or create a logger instance

    Args:
        name: Logger name (usually __name__)

    Returns:
        Logger instance
    """
    return setup_logger(name)


# Create a default application logger
app_logger = get_logger("ai_web_scraper")


def log_request_start(url: str, request_id: str = None):
    """Log the start of a scraping request"""
    if request_id:
        app_logger.info(f"[{request_id}] Starting scraping request for URL: {url}")
    else:
        app_logger.info(f"Starting scraping request for URL: {url}")


def log_request_end(url: str, success: bool, request_id: str = None):
    """Log the end of a scraping request"""
    status = "SUCCESS" if success else "FAILED"
    if request_id:
        app_logger.info(f"[{request_id}] Request {status} for URL: {url}")
    else:
        app_logger.info(f"Request {status} for URL: {url}")


def log_error_with_context(error: Exception, context: dict):
    """
    Log error with additional context information

    Args:
        error: The exception that occurred
        context: Dictionary with contextual information
    """
    app_logger.error(
        f"Error occurred: {type(error).__name__}: {str(error)} | Context: {context}",
        exc_info=True
    )