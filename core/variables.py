import re
from typing import Any,Dict

"""变量管理：从响应中提取变量、替换请求中的变量"""

class VariableManager:
    #初始化，空字典_vars，_vars前面的下划线表示“这是内部变量，不要直接访问”
    def __init__(self):
        self._vars:Dict[str,Any]={}

    #设置变量
    def set(self,name:str,value:Any):
        self._vars[name]=value

    #递归遍历data，把所有“%{token}”替换成实际的值
    def replace(self,data:Any) -> Any:
        """递归替换字符串中的${var_name}"""
        if isinstance(data,dict):
            return {k:self.replace(v) for k,v in data.items()}
        elif isinstance(data,list):
            return [self.replace(item) for item in data]
        elif isinstance(data,str):
            pattern = r'\$\{([^}]+)\}'
            def replacer(match):
                var_name=match.group(1)
                return str(self._vars.get(var_name,match.group(0)))
            return re.sub(pattern,replacer,data)
        else:
            return data

    #从响应中提取数据，存到变量里
    def extract_from_response(self,extract_config:Dict,response_json:Dict):
        """从响应中提取数据，存到变量里"""
        for var_name,path in extract_config.items():
            parts=path.split(".")
            value=response_json
            for part in parts:
                value=value[part]
            self.set(var_name,value)
