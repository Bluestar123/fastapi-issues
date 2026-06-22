from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(issues_router)
app.middleware("http")(timing_middleware)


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
