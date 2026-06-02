from asyncio.streams import StreamReaderProtocol

import allure

def test_api(case,api_client,var_manager):
    """测试入口：所有用例自动发现、自动注入"""
    #判断是否为多步骤用例
    if "steps" in case:
        for step in case["steps"]:
            #替换变量
            step=var_manager.replace(step)
            req=step["request"]

            response=api_client.request(
                method=req["method"],
                path=req["path"],
                headers=req.get("headers"),
                params=req.get("params"),
                json=req.get("json"),
                data=req.get("data")
            )

            assert response.status_code == step["response"]["status_code"]

            if 'extract' in step:
                var_manager.extract_from_response(step['extract'],response.json())

            if 'contains' in step['response']:
                assert step['response']['contains'] in response.text
        #多步骤用例执行完毕，直接返回，不再执行后续代码 
        return

    #单步骤用例执行
    #替换变量
    case=var_manager.replace(case)
    req=case["request"]
    response=api_client.request(
        method=req["method"],
        path=req["path"],
        headers=req.get("headers"),
        params=req.get("params"),
        json=req.get("json"),
        data=req.get("data")
    )

    expected_status=case["response"]["status_code"]
    assert response.status_code == expected_status

    if 'extract' in case:
        var_manager.extract_from_response(case['extract'],response.json())

    if 'contains' in case['response']:  
        assert case['response']['contains'] in response.text