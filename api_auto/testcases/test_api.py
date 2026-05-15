import pytest
import allure
from common.logger import logger
from data.data_loader import DataLoader
from config.config import Config
from common.request_handler import request_handler
from common.response_handler import response_handler

class TestAPI:
    """API测试类"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """测试前置"""
        self.req = request_handler
        self.resp_handler = response_handler
    
    def _execute_test(self, test_case):
        """
        执行单个测试用例
        :param test_case: 测试用例数据
        """
        # 获取用例信息
        case_name = test_case.get("name", "未命名用例")
        description = test_case.get("description", "")
        method = test_case.get("method", "GET")
        url = test_case.get("url", "")
        params = test_case.get("params", {})
        data = test_case.get("data", {})
        json_data = test_case.get("json_data", {})
        token = test_case.get("token")  # None使用全局token, False不使用, str使用指定token
        headers = test_case.get("headers", {})
        expected = test_case.get("expected", {})
        
        # Allure报告描述
        allure.dynamic.title(case_name)
        allure.dynamic.description(description)
        
        logger.info(f"\n{'='*60}")
        logger.info(f"执行用例: {case_name}")
        logger.info(f"用例描述: {description}")
        
        # 发送请求
        response = self.req.request(
            method=method,
            url=url,
            params=params,
            data=data if data else None,
            json_data=json_data if json_data else None,
            headers=headers if headers else None,
            token=token
        )
        
        # 断言状态码
        expected_status = expected.get("status_code")
        if expected_status is not None:
            self.resp_handler.assert_status_code(response, expected_status)
        
        # 断言响应字段
        expected_fields = expected.get("response_fields", [])
        if expected_fields:
            self.resp_handler.assert_response_fields(response, expected_fields)
        
        # 断言字段值
        field_values = expected.get("field_values", {})
        for field_path, expected_value in field_values.items():
            self.resp_handler.assert_field_value(response, field_path, expected_value)
        
        # 断言响应时间
        max_response_time = expected.get("max_response_time")
        if max_response_time:
            self.resp_handler.assert_response_time(response, max_response_time)
        
        logger.info(f"用例执行完成: {case_name} ✓\n")
        
        return response
    
    @pytest.mark.parametrize("test_case", 
        DataLoader.load_yaml(Config.TEST_DATA_FILE)["test_cases"])
    def test_api_case(self, test_case):
        """
        数据驱动测试
        所有YAML中的用例都会执行
        """
        self._execute_test(test_case)

# 如果需要单独测试某个用例，可以使用下面的方法
class TestAPISpecific:
    """特定场景测试"""
    
    def test_get_request(self):
        """测试GET请求"""
        test_case = DataLoader.get_case_by_name(
            Config.TEST_DATA_FILE, 
            "测试GET请求-带参数"
        )
        if test_case:
            TestAPI()._execute_test(test_case)
    
    def test_post_json_request(self):
        """测试POST JSON请求"""
        test_case = DataLoader.get_case_by_name(
            Config.TEST_DATA_FILE,
            "测试POST请求-JSON数据"
        )
        if test_case:
            TestAPI()._execute_test(test_case)