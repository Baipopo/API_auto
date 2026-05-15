import yaml
import os
from common.logger import logger

class DataLoader:
    """数据驱动加载类"""
    
    @staticmethod
    def load_yaml(file_path):
        """
        加载YAML文件
        :param file_path: YAML文件路径
        :return: 解析后的数据
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                logger.info(f"成功加载YAML文件: {file_path}")
                return data
        except FileNotFoundError:
            logger.error(f"文件不存在: {file_path}")
            raise
        except yaml.YAMLError as e:
            logger.error(f"YAML解析错误: {str(e)}")
            raise
    
    @staticmethod
    def get_test_cases(file_path, case_type=None):
        """
        获取测试用例
        :param file_path: YAML文件路径
        :param case_type: 用例类型筛选
        :return: 测试用例列表
        """
        all_data = DataLoader.load_yaml(file_path)
        test_cases = all_data.get("test_cases", [])
        
        if case_type:
            test_cases = [case for case in test_cases if case.get("type") == case_type]
        
        return test_cases
    
    @staticmethod
    def get_case_by_name(file_path, case_name):
        """
        根据用例名称获取用例
        :param file_path: YAML文件路径
        :param case_name: 用例名称
        :return: 单个测试用例
        """
        test_cases = DataLoader.get_test_cases(file_path)
        for case in test_cases:
            if case.get("name") == case_name:
                return case
        logger.warning(f"未找到用例: {case_name}")
        return None

# 创建全局数据加载实例
data_loader = DataLoader()