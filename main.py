from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.middleware.timer import timing_middleware
from app.routes.issues import router as issues_router

# FastAPI 应用实例。`fastapi dev main.py` 会从这里找到 `app` 并启动服务。
app = FastAPI()

# CORS 中间件用于允许浏览器端跨域调用 API。
# 当前配置完全放开，适合本地开发；生产环境通常需要收窄 allow_origins。
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 issues 路由。该 router 自带 `/api/v1/issues` 前缀和基础鉴权依赖。
app.include_router(issues_router)

# 注册请求耗时统计中间件。每个 HTTP 响应都会带上 `X-Process-Time` 响应头。
app.middleware("http")(timing_middleware)


# 下面是早期练习用的内存版 items API 示例，当前没有启用。
# items = [
#     {"id": 1, "name": "Foo"},
#     {"id": 2, "name": "Bar"},
#     {"id": 3, "name": "Baz"},
#     {"id": 4, "name": "Qux"},
#     {"id": 5, "name": "Quux"},
#     {"id": 6, "name": "Corge"},
#     {"id": 7, "name": "Grault"},
#     {"id": 8, "name": "Garply"},
#     {"id": 9, "name": "Waldo"},
#     {"id": 10, "name": "Fred"},
# ]


# @app.get("/health")
# def health_check():
#     return {"status": "Healthy"}


# @app.get("/items")
# def read_items(page: int = 0, pageSize: int = 10):
#     offset = (page - 1) * pageSize
#     return items[offset: offset + pageSize]
#     # return items


# @app.get("/items/{item_id}")
# def read_item(item_id: int):
#     for item in items:
#         if item["id"] == item_id:
#             return item
#     return {"error": "Item not found"}


# @app.post('/items')
# def create_item(item: dict):
#     print(item)
#     items.append(item)
#     return item
