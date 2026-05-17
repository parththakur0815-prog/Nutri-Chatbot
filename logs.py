"""
Logging configuration for Nutri-Chatbot
"""

import logging
import os
from config import LOG_LEVEL, LOG_FILE, LOG_FORMAT, LOG_DIR

# Create logs directory if it doesn't exist
os.makedirs(LOG_DIR, exist_ok=True)


def setup_logger(name, log_file=LOG_FILE, log_level=LOG_LEVEL):
    """
    Configure and return a logger instance
    
    Args:
        name: Logger name (usually __name__)
        log_file: Path to log file
        log_level: Logging level
    
    Returns:
        Configured logger instance
    """
    
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level))
    
    # Create formatter
    formatter = logging.Formatter(LOG_FORMAT)
    
    # File handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(getattr(logging, log_level))
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, log_level))
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    return logger


# Create root logger
root_logger = setup_logger("NutriChatbot")

# Log application startup
root_logger.info("=" * 60)
root_logger.info("Nutri-Chatbot Application Started")
root_logger.info("=" * 60)
