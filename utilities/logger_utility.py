import os
import logging

class LoggerUtility:
    @staticmethod
    def get_logger(name=__name__):
        logger = logging.getLogger(name)
        
        # If logger is already configured, return it to avoid duplicate handlers
        if logger.handlers:
            return logger
            
        logger.setLevel(logging.INFO)

        # Create logs directory if it doesn't exist
        current_dir = os.path.dirname(os.path.abspath(__file__))
        logs_dir = os.path.join(current_dir, "..", "logs")
        if not os.path.exists(logs_dir):
            os.makedirs(logs_dir)

        log_file = os.path.join(logs_dir, "automation.log")

        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # File Handler
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # Stream Handler (Console)
        stream_handler = logging.StreamHandler()
        stream_handler.setLevel(logging.INFO)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

        # Prevent logging from propagating to root logger to avoid double logging in pytest
        logger.propagate = False

        return logger
