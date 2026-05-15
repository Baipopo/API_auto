import os

class Config:
    """配置管理类"""
    # 项目根目录
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # 基础URL
    BASE_URL = "https://httpbin.org"  # 示例API，替换为你的实际地址
    
    # Token配置
    TOKEN_URL = "/post"  # 获取token的接口
    TOKEN_USERNAME = "admin"
    TOKEN_PASSWORD = "admin123"
    
    # 日志配置
    LOG_DIR = os.path.join(BASE_DIR, "logs")
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # 报告配置
    REPORT_DIR = os.path.join(BASE_DIR, "reports")
    
    # 数据文件路径
    TEST_DATA_DIR = os.path.join(BASE_DIR, "data")
    TEST_DATA_FILE = os.path.join(TEST_DATA_DIR, "test_data.yaml")
    
    # 请求超时时间(秒)
    REQUEST_TIMEOUT = 30