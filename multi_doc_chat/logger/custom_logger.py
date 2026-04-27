import os
import logging
from datetime import datetime
import structlog


class CustomLogger:
    def __init__(self, log_dir="logs"): # “When this class is created, set up a logging folder (default = logs)”
        self.logs_dir = os.path.join(os.getcwd(), log_dir) 
        os.makedirs(self.logs_dir, exist_ok=True)
        log_file = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
        self.log_file_path = os.path.join(self.logs_dir, log_file)

    def get_logger(self, name=__file__): # “This method will create a logger with the name of the file that calls it” 
        logger_name = os.path.basename(name)  # “Extract just the file name from the full path for cleaner logging”

        file_handler = logging.FileHandler(self.log_file_path)
        file_handler.setLevel(logging.INFO) # “Set the logging level to INFO for the file handler”
        file_handler.setFormatter(logging.Formatter("%(message)s")) #Defines how logs look in file "%(message)s" → only print message (no timestamp, no level)

        console_handler = logging.StreamHandler() # “Create a handler for logging to the console (terminal)”
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(logging.Formatter("%(message)s"))

        logging.basicConfig(
            level=logging.INFO,
            format="%(message)s",
            handlers=[console_handler, file_handler]
        )
        # Configure structlog to use the standard library's logging and format logs as JSON with timestamps and log levels
        structlog.configure(
            processors=[
                structlog.processors.TimeStamper(fmt="iso", utc=True, key="timestamp"), # Adds time to logs
                structlog.processors.add_log_level,
                structlog.processors.EventRenamer(to="event"),
                structlog.processors.JSONRenderer() # Formats logs as JSON for better structure and readability
            ],
            logger_factory=structlog.stdlib.LoggerFactory(), # Use the standard library's logging system as the backend for structlog
            cache_logger_on_first_use=True, # Cache the logger instance for better performance after the first use
        )

        return structlog.get_logger(logger_name) # “Return a structlog logger instance with the specified name, which will be used for logging throughout the application”

    


