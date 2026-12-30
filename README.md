# API 接口自动化测试框架

基于 Python + pytest + requests + YAML 的接口自动化测试框架，以 [JSONPlaceholder](https://jsonplaceholder.typicode.com) 的 `posts` 接口为被测对象，覆盖 GET、POST、PUT、DELETE，并接入 Allure 测试报告。

## 技术栈

| 类别 | 技术 |
|---|---|
| 语言 | Python 3 |
| 测试框架 | pytest |
| HTTP 请求 | requests |
| 测试数据 | YAML（PyYAML） |
| 测试报告 | allure-pytest、Allure CLI |
| 版本管理 | Git、GitHub |

## 功能

- `ApiClient` 封装请求方法，统一管理 `base_url`、请求方法和超时时间
- 使用 `requests.Session` 复用会话
- 使用 fixture 管理公共前置条件
- 使用 YAML 管理测试数据，实现数据与代码分离
- 使用 `@pytest.mark.parametrize` 实现参数化测试
- 接入 Allure，生成可视化测试报告
- 覆盖 GET、POST、PUT、DELETE，共 7 条测试用例

## 项目结构

```text
api-test-framework/
├── api_test/
│   ├── api/
│   │   ├── __init__.py
│   │   └── client.py          # 接口请求封装
│   ├── data/
│   │   └── posts.yaml         # YAML 测试数据
│   ├── testcases/
│   │   ├── __init__.py
│   │   └── test_post.py       # 接口测试用例
│   ├── conftest.py            # 公共 fixture
│   ├── pytest.ini             # pytest 配置
│   └── requirements.txt       # 项目依赖
├── .gitignore
└── README.md
```

## 快速开始

```bash
cd api_test
pip install -r requirements.txt
pytest
```

建议使用虚拟环境：

```powershell
cd api_test
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
```

`pytest.ini` 中已经配置：

- `testpaths = testcases`：只运行 `testcases` 目录下的用例
- `pythonpath = .`：把当前目录加入 Python 模块搜索路径
- `addopts = -v --alluredir=reports`：显示详细结果，同时把 Allure 原始结果写入 `reports/`

## Allure 测试报告

`allure-pytest` 已包含在 `requirements.txt` 中。生成并查看网页报告还需要在本机安装 **Java** 和 **Allure CLI**。

```bash
pytest
allure serve reports
```

执行后会自动在浏览器打开报告，能看到 7 条用例的执行结果。

如果终端提示找不到 `allure` 命令，可以：

- 把 Allure CLI 的 `bin` 目录加入 PATH；或者
- 直接使用 `allure.bat` 的完整路径，例如：

```powershell
& "<Allure CLI 安装目录>\bin\allure.bat" serve reports
```

## 测试用例

| 用例 | 请求 | 校验点 |
|---|---|---|
| `test_get` | GET `/posts/1` | 状态码 200，返回 `id` 为 1 |
| `test_create_post` | POST `/posts` | 状态码 201，返回 `title` 与 YAML 数据一致 |
| `test_get_post_param` | GET `/posts/{post_id}` | 状态码 200，返回 `id` 与 `post_id` 一致 |
| `test_update_post` | PUT `/posts/1` | 状态码 200，返回 `title` 与请求数据一致 |
| `test_delete_post` | DELETE `/posts/1` | 状态码 200 |

其中 `test_get_post_param` 使用参数化依次运行 `post_id = 1、2、3`，加上其余 4 个测试，共 7 条。

## 设计说明

- **接口层**：`api/client.py` 中的 `ApiClient` 封装 `get`、`post`、`put`、`delete`，统一拼接 URL，默认超时 10 秒
- **fixture 层**：`conftest.py` 提供 session 级 `base_url` 和 `client`，所有用例复用同一个会话
- **数据层**：`data/posts.yaml` 保存创建文章所需的测试数据
- **用例层**：`testcases/test_post.py` 只关注请求和断言，不直接操作 `requests`
- **报告**：pytest 运行时通过 `--alluredir=reports` 输出原始结果，再用 Allure CLI 查看报告

## 注意事项

- 测试依赖公网服务 `https://jsonplaceholder.typicode.com`，运行需要联网
- `POST`、`PUT`、`DELETE` 使用的是 JSONPlaceholder 的演示接口，服务端不会真实持久化数据，因此不需要清理测试数据
- 当前版本聚焦基础接口自动化和数据驱动，尚未包含登录 Token、MySQL 数据校验和日志，后续可继续补充

## 本地验证环境

- Python 3.13
- pytest 9.2
- requests 2.34
- allure-pytest 2.17
- Allure CLI 2.46.2
- OpenJDK 21
