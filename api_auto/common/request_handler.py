import requests
import json
from common.logger import logger
from config.config import Config
from utils.token_manager import token_manager

class RequestHandler:
    """请求处理类"""
    
    def __init__(self, base_url=None):
        self.session = requests.Session()
        self.base_url = base_url or Config.BASE_URL
    
    def _build_headers(self, headers=None, token=None):
        """
        构建请求头
        :param headers: 自定义请求头
        :param token: token字符串，可为空
        :return: 合并后的请求头
        """
        default_headers = {
            "Content-Type": "application/json",
            "User-Agent": "ApiTestFramework/1.0"
        }
        
        # 如果传入了token，添加到请求头
        if token:
            default_headers["Authorization"] = f"Bearer {token}" if not token.startswith("Bearer") else token
        elif token is False:
            # 如果明确传入False，表示不使用token
            pass
        else:
            # 如果token为None，尝试使用全局token
            global_token = token_manager.get_token_with_type()
            if global_token:
                default_headers["Authorization"] = global_token
        
        # 合并自定义headers
        if headers:
            default_headers.update(headers)
        
        return default_headers
    
    def _log_request(self, method, url, headers, params=None, data=None, json_data=None):
        """记录请求日志"""
        logger.info(f"{'='*50}")
        logger.info(f"请求方法: {method}")
        logger.info(f"请求URL: {url}")
        logger.info(f"请求头: {json.dumps(headers, ensure_ascii=False, indent=2)}")
        if params:
            logger.info(f"请求参数(params): {json.dumps(params, ensure_ascii=False, indent=2)}")
        if data:
            logger.info(f"请求数据(data): {json.dumps(data, ensure_ascii=False, indent=2)}")
        if json_data:
            logger.info(f"请求数据(json): {json.dumps(json_data, ensure_ascii=False, indent=2)}")
    
    def _log_response(self, response):
        """记录响应日志"""
        logger.info(f"响应状态码: {response.status_code}")
        try:
            logger.info(f"响应内容: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
        except:
            logger.info(f"响应内容: {response.text[:500]}")
        logger.info(f"{'='*50}\n")
    
    def request(self, method, url, headers=None, params=None, data=None, 
                json_data=None, token=None, **kwargs):
        """
        统一请求方法
        :param method: 请求方法
        :param url: 请求路径
        :param headers: 请求头
        :param params: URL参数
        :param data: 表单数据
        :param json_data: JSON数据
        :param token: token，可传空(None-使用全局token, False-不使用token, str-使用指定token)
        :return: Response对象
        """
        # 构建完整URL
        full_url = self.base_url + url if not url.startswith("http") else url
        
        # 构建请求头
        request_headers = self._build_headers(headers, token)
        
        # 记录请求日志
        self._log_request(method, full_url, request_headers, params, data, json_data)
        
        try:
            # 发送请求
            response = self.session.request(
                method=method.upper(),
                url=full_url,
                headers=request_headers,
                params=params,
                data=data,
                json=json_data,
                timeout=Config.REQUEST_TIMEOUT,
                **kwargs
            )
            
            # 记录响应日志
            self._log_response(response)
            
            return response
            
        except requests.exceptions.Timeout:
            logger.error(f"请求超时: {full_url}")
            raise
        except requests.exceptions.ConnectionError:
            logger.error(f"连接错误: {full_url}")
            raise
        except Exception as e:
            logger.error(f"请求异常: {str(e)}")
            raise
    
    def get(self, url, **kwargs):
        """GET请求"""
        return self.request("GET", url, **kwargs)
    
    def post(self, url, **kwargs):
        """POST请求"""
        return self.request("POST", url, **kwargs)
    
    def put(self, url, **kwargs):
        """PUT请求"""
        return self.request("PUT", url, **kwargs)
    
    def delete(self, url, **kwargs):
        """DELETE请求"""
        return self.request("DELETE", url, **kwargs)
    
    def patch(self, url, **kwargs):
        """PATCH请求"""
        return self.request("PATCH", url, **kwargs)

# 创建全局请求实例
request_handler = RequestHandler()