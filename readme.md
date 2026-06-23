- uv venv
- source .venv/bin/activate

- pip install "fastapi[standard]"

- fastapi dev main.py

## 项目结构

- `main.py`：应用入口，创建 FastAPI 实例，注册 CORS 中间件、请求耗时中间件和 issue 路由。
- `app/routes/issues.py`：Issue 的 CRUD 接口，包括列表、创建、详情、更新和删除。
- `app/guards/auth_guard.py`：模拟 bearer token 鉴权，并按 `admin` / `user` 角色控制访问。
- `app/schemas.py`：Pydantic 数据模型，负责请求体和响应体的字段校验。
- `app/storage.py`：文件存储层，负责读写 `data/issues.json`。
- `app/middleware/timer.py`：请求耗时统计中间件，在响应头写入 `X-Process-Time`。

## 执行链路

1. 运行 `fastapi dev main.py` 后，FastAPI 读取 `main.py` 中的 `app` 实例。
2. `main.py` 先注册 CORS 中间件，再注册 `/api/v1/issues` 路由，最后挂载请求耗时中间件。
3. 客户端请求进入应用后，会先经过中间件，再进入匹配到的路由函数。
4. `/api/v1/issues` 下的所有接口都会先执行 `user_guard`，要求请求头带有效 bearer token。
5. 创建、更新、删除接口额外执行 `admin_guard`，只有 `admin_token` 对应的 admin 用户可以操作。
6. 路由函数通过 `schemas.py` 中的模型校验请求体，并通过 `storage.py` 读取或写入 `data/issues.json`。
7. 路由返回字典或列表后，FastAPI 按 `response_model` 转成响应结构。
8. 响应返回前，`timing_middleware` 会写入 `X-Process-Time` 响应头，表示本次请求处理耗时。

## 调用示例

普通用户读取：

```bash
curl -H "Authorization: Bearer user_token" http://127.0.0.1:8000/api/v1/issues/
```

管理员创建：

```bash
curl -X POST http://127.0.0.1:8000/api/v1/issues/ \
  -H "Authorization: Bearer admin_token" \
  -H "Content-Type: application/json" \
  -d '{"title":"Login bug","description":"Login fails on Safari","priority":"high"}'
```
