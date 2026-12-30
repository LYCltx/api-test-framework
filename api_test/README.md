# 接口自动化测试框架（Python + pytest + requests + YAML）

## 目录结构

    api/          接口请求封装（ApiClient）
    data/         YAML 测试数据
    testcases/    测试用例
    conftest.py   公共 fixture（base_url、client）
    pytest.ini    pytest 配置

## 怎么运行

    pip install -r requirements.txt
    pytest

## 设计说明

- ApiClient 封装 requests，统一 base_url 与超时，复用 Session
- fixture 管理 session 级 client，复用连接
- 测试数据与代码分离，存在 data/*.yaml
