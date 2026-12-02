import logging
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path

def get_roblox_logger(name: str = 'rbx_utils', log_dir: str = 'logs'):
    os.makedirs(log_dir, exist_ok=True)
    log_path = Path(log_dir) / f'{name}.log'
    
    # Unusual approach: using a filter to inject contextual meta into logs
    class RobloxFilter(logging.Filter):
        def filter(self, record):
            record.game_engine = 'Roblox-64'
            return True

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Rotation: 5MB files, keeping 3 backups
    handler = RotatingFileHandler(
        log_path, 
        maxBytes=5 * 1024 * 1024, 
        backupCount=3
    )
    
    formatter = logging.Formatter(
        '[%(asctime)s] [%(game_engine)s] [%(levelname)s]: %(message)s'
    )
    
    handler.setFormatter(formatter)
    logger.addFilter(RobloxFilter())
    
    if not logger.handlers:
        logger.addHandler(handler)
        
    # Stream handler for console development
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    logger.addHandler(console)
    
    return logger