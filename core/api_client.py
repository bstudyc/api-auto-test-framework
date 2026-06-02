import requests
import allure
from utils.logger import logger

class APIClient:
    def __init__(self,base_url:str,timeout:int=30):
        self.base_url=base_url
        self.timeout=timeout
        self.session=requests.Session()

    def request(self,method:str,path:str,**kwargs):
        """统一请求入口"""
        url=f"{self.base_url}{path}"

        if 'timeout' not in kwargs:
            kwargs['timeout']=self.timeout

        logger.info(f"{method}{url}")
        allure.attach(f"{method}{url}",name="请求url",attachment_type=allure.attachment_type.TEXT)

        if 'headers' in kwargs:
            allure.attach(str(kwargs['headers']),name="请求头",attachment_type=allure.attachment_type.JSON)
        if 'json' in kwargs:
            allure.attach(str(kwargs['json']),name="请求体",attachment_type=allure.attachment_type.JSON)
        
        response=self.session.request(method,url,**kwargs)
        logger.info(f"响应状态码：{response.status_code}")
        allure.attach(f"响应状态码：{response.status_code}",name="响应状态码",attachment_type=allure.attachment_type.TEXT)
        allure.attach(f"响应内容：{response.text[:500]}",name="响应内容",attachment_type=allure.attachment_type.TEXT)

        return response

    #api_client.get("/user")等价于api_client.request("GET","/user")
    def get(self,path:str,**kwargs):
        return self.request("GET",path,**kwargs)

    def post(self,path:str,**kwargs):
        return self.request("POST",path,**kwargs)