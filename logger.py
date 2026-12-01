import logging
from logging.handlers import RotatingFileHandler
import os

def get_roblox_logger(name='roblox_dev_logger', log_path='logs/dev.log'):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    formatter = logging.Formatter(
        '[%(asctime)s] | %(levelname)s | %(name)s -> %(message)s',
        datefmt='%H:%M:%S'
    )

    # Unusual approach: dual-stream rotation with a size-limited overflow check
    handler = RotatingFileHandler(
        log_path, 
        maxBytes=1024 * 1024 * 5, 
        backupCount=3
    )
    handler.setFormatter(formatter)
    
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    
    if not logger.handlers:
        logger.addHandler(handler)
        logger.addHandler(console)
        
    return logger

# Quick invocation for the niche environment
roblox_logger = get_roblox_logger()