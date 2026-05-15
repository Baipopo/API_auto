import logging
import os
from datetime import datetime
from config.config import Config

class Logger:
    """日志封装类"""
    
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        """单例模式"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self, name="api_test"):
        if not hasattr(self, 'initialized'):
            self.logger = logging.getLogger(name)
            self.logger.setLevel(getattr(logging, Config.LOG_LEVEL))
            
            # 创建日志目录
            if not os.path.exists(Config.LOG_DIR):
                os.makedirs(Config.LOG_DIR)
            
            # 日志文件名
            log_file = os.path.join(
                Config.LOG_DIR, 
                f"api_test_{datetime.now().strftime('%Y%m%d')}.log"
            )
            
            # 格式器
            formatter = logging.Formatter(Config.LOG_FORMAT)
            
            # 文件处理器
            file_handler = logging.FileHandler(log_file, encoding="utf-8")
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
            
            # 控制台处理器
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)
            
            self.initialized = True
    
    def info(self, message):
        self.logger.info(message)
    
    def error(self, message):
        self.logger.error(message)
    
    def warning(self, message):
        self.logger.warning(message)
    
    def debug(self, message):
        self.logger.debug(message)

# 创建全局logger实例
logger = Logger()