import requests
import time
from common.logger import logger
from config.config import Config

class TokenManager:
    """Token管理类"""
    
    def __init__(self):
        self.token = None
        self.expire_time = 0
        self.token_type = "Bearer"
    
    def get_token(self, username=None, password=None, token_url=None):
        """
        获取Token
        :param username: 用户名
        :param password: 密码
        :param token_url: 获取token的接口地址
        :return: token字符串
        """
        # 如果token未过期，直接返回
        if self.token and time.time() < self.expire_time:
            return self.token
        
        # 使用配置的默认值
        username = username or Config.TOKEN_USERNAME
        password = password or Config.TOKEN_PASSWORD
        token_url = token_url or Config.TOKEN_URL
        
        try:
            logger.info("开始获取Token...")
            
            # 这里根据实际接口调整请求参数
            payload = {
                "username": username,
                "password": password
            }
            
            response = requests.post(
                url=Config.BASE_URL + token_url,
                json=payload,
                timeout=Config.REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                # 根据实际返回格式提取token
                # 这里假设返回格式为 {"token": "xxx", "expire_time": 3600}
                resp_data = response.json()
                self.token = resp_data.get("json", {}).get("username") or resp_data.get("token", "test_token")
                # 设置过期时间(秒)，默认1小时
                expire_in = resp_data.get("expire_time", 3600)
                self.expire_time = time.time() + expire_in - 60  # 提前60秒过期
                
                logger.info(f"Token获取成功: {self.token[:20]}...")
                return self.token
            else:
                logger.error(f"获取Token失败，状态码: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"获取Token异常: {str(e)}")
            return None
    
    def set_token(self, token, token_type="Bearer"):
        """手动设置Token"""
        self.token = token
        self.token_type = token_type
        logger.info(f"手动设置Token: {token[:20]}...")
    
    def get_token_with_type(self):
        """获取带类型的Token"""
        if self.token:
            return f"{self.token_type} {self.token}" if self.token_type else self.token
        return None
    
    def clear_token(self):
        """清除Token"""
        self.token = None
        self.expire_time = 0
        logger.info("Token已清除")

# 创建全局token管理实例
token_manager = TokenManager()