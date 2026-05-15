import pytest
import os
from config.config import Config
from common.request_handler import RequestHandler
from common.response_handler import ResponseHandler
from common.logger import logger
from utils.token_manager import token_manager
from data.data_loader import DataLoader

@pytest.fixture(scope="session")
def base_request():
    """创建请求处理器"""
    req = RequestHandler()
    logger.info("初始化请求处理器")
    return req

@pytest.fixture(scope="session")
def base_response():
    """创建响应处理器"""
    return ResponseHandler()

@pytest.fixture(scope="function")
def setup_token():
    """每个测试用例前获取token"""
    # 获取token
    token = token_manager.get_token()
    logger.info(f"测试用例前置: 获取Token")
    yield token
    # 测试用例后清理
    logger.info("测试用例后置: 完成")

@pytest.fixture(scope="session")
def test_data():
    """加载测试数据"""
    data = DataLoader.load_yaml(Config.TEST_DATA_FILE)
    logger.info(f"加载测试数据成功，共{len(data.get('test_cases', []))}条用例")
    return data

def pytest_configure(config):
    """pytest配置"""
    # 创建报告目录
    if not os.path.exists(Config.REPORT_DIR):
        os.makedirs(Config.REPORT_DIR)
    if not os.path.exists(Config.LOG_DIR):
        os.makedirs(Config.LOG_DIR)

# 添加自定义命令行选项
def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="test",
        help="测试环境: test, staging, prod"
    )
    parser.addoption(
        "--token",
        action="store",
        default=None,
        help="手动指定token"
    )