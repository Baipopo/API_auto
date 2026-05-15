import json
import re
from common.logger import logger

class ResponseHandler:
    """响应处理断言类"""
    
    @staticmethod
    def assert_status_code(response, expected_code):
        """
        断言状态码
        :param response: 响应对象
        :param expected_code: 期望的状态码
        """
        actual_code = response.status_code
        assert actual_code == expected_code, \
            f"状态码断言失败: 期望={expected_code}, 实际={actual_code}"
        logger.info(f"✓ 状态码断言成功: {actual_code}")
    
    @staticmethod
    def assert_field_exists(response, field_path):
        """
        断言字段存在
        :param response: 响应对象
        :param field_path: 字段路径，支持点号分隔，如 "data.user.name"
        """
        try:
            data = response.json()
            value = ResponseHandler._get_field_value(data, field_path)
            logger.info(f"✓ 字段存在断言成功: {field_path} = {value}")
            return value
        except Exception as e:
            error_msg = f"字段不存在或获取失败: {field_path}, 错误: {str(e)}"
            logger.error(error_msg)
            raise AssertionError(error_msg)
    
    @staticmethod
    def assert_field_value(response, field_path, expected_value):
        """
        断言字段值
        :param response: 响应对象
        :param field_path: 字段路径
        :param expected_value: 期望值
        """
        actual_value = ResponseHandler.assert_field_exists(response, field_path)
        assert actual_value == expected_value, \
            f"字段值断言失败: {field_path} 期望={expected_value}, 实际={actual_value}"
        logger.info(f"✓ 字段值断言成功: {field_path} = {actual_value}")
    
    @staticmethod
    def assert_field_contains(response, field_path, substring):
        """
        断言字段值包含指定字符串
        :param response: 响应对象
        :param field_path: 字段路径
        :param substring: 应包含的字符串
        """
        actual_value = ResponseHandler.assert_field_exists(response, field_path)
        assert substring in str(actual_value), \
            f"字段值不包含期望字符串: {field_path} 实际值={actual_value}, 期望包含={substring}"
        logger.info(f"✓ 字段包含断言成功: {field_path} 包含 {substring}")
    
    @staticmethod
    def assert_field_not_empty(response, field_path):
        """
        断言字段值不为空
        :param response: 响应对象
        :param field_path: 字段路径
        """
        actual_value = ResponseHandler.assert_field_exists(response, field_path)
        assert actual_value is not None and actual_value != "", \
            f"字段值为空: {field_path}"
        logger.info(f"✓ 字段非空断言成功: {field_path} = {actual_value}")
    
    @staticmethod
    def assert_response_time(response, max_time):
        """
        断言响应时间
        :param response: 响应对象
        :param max_time: 最大响应时间(秒)
        """
        actual_time = response.elapsed.total_seconds()
        assert actual_time <= max_time, \
            f"响应时间超限: 实际={actual_time:.3f}s, 最大允许={max_time}s"
        logger.info(f"✓ 响应时间断言成功: {actual_time:.3f}s")
    
    @staticmethod
    def assert_json_format(response):
        """
        断言响应是JSON格式
        :param response: 响应对象
        """
        try:
            data = response.json()
            assert isinstance(data, (dict, list)), \
                "响应不是有效的JSON格式"
            logger.info("✓ JSON格式断言成功")
            return data
        except (json.JSONDecodeError, AssertionError) as e:
            error_msg = f"JSON格式断言失败: {str(e)}"
            logger.error(error_msg)
            raise AssertionError(error_msg)
    
    @staticmethod
    def assert_response_fields(response, expected_fields):
        """
        批量断言响应字段存在
        :param response: 响应对象
        :param expected_fields: 期望字段列表
        """
        failed_fields = []
        for field in expected_fields:
            try:
                ResponseHandler.assert_field_exists(response, field)
            except AssertionError:
                failed_fields.append(field)
        
        if failed_fields:
            error_msg = f"以下字段不存在: {', '.join(failed_fields)}"
            logger.error(error_msg)
            raise AssertionError(error_msg)
        
        logger.info(f"✓ 所有期望字段存在: {expected_fields}")
    
    @staticmethod
    def _get_field_value(data, field_path):
        """
        根据字段路径获取值
        :param data: 数据字典
        :param field_path: 字段路径，如 "data.items.0.name"
        :return: 字段值
        """
        keys = field_path.split(".")
        value = data
        
        for key in keys:
            if isinstance(value, list):
                # 如果是数组索引
                if key.isdigit():
                    key = int(key)
                else:
                    raise KeyError(f"列表索引必须是数字: {key}")
            value = value[key]
        
        return value

# 创建全局响应处理实例
response_handler = ResponseHandler()