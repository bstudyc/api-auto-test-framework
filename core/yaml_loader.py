import yaml
import os
from typing import List,Dict,Any

"""加载YAML文件"""

#加载单个YAML文件
def load_yaml_file(file_path: str) -> Dict[str,Any]:
    with open(file_path,"r",encoding="utf-8") as f:
        return yaml.safe_load(f)


 #自动扫描testcases目录下所有.yaml文件，返回所有用例
def load_all_yaml_cases(testcases_dir: str = "testcases") -> List[Dict[str,Any]]:
    all_cases=[]
    for root,dirs,files in os.walk(testcases_dir):
        for file in files:
            if file.endswith(('.yaml','.yml')):
                file_path=os.path.join(root,file)
                cases=load_yaml_file(file_path)
                if isinstance(cases,list):
                    for case in cases:
                        case['_source_file']=file_path #给每个用例添加一个隐藏字段，记录它来自哪个文件，方便调试
                    all_cases.extend(cases)
                else:
                    logger.info(f"警告：{file_path}格式不正确（应该是列表格式）")

    return all_cases