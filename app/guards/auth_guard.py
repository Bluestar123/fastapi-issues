from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import List

# 模拟用户表：key 是客户端传入的 bearer token，value 是解析后的用户信息。
# 示例请求头：
#   Authorization: Bearer admin_token
USERS_DB = {
    "admin_token": {"id": 1, "username": "admin", "role": "admin"},
    "user_token": {"id": 2, "username": "user", "role": "user"},
}

# HTTPBearer 会从 Authorization 请求头里提取 Bearer token。
security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """从 bearer token 中解析并校验当前用户。"""
    token = credentials.credentials
    user = USERS_DB.get(token)

    # token 不存在或无法匹配用户时，返回 401，表示未通过身份认证。
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


class Guard:
    """基于角色的访问控制依赖。

    FastAPI 会调用 `__call__`，先通过 get_current_user 拿到用户，再判断角色。
    """

    def __init__(self, allowed_roles: List[str]):
        # 允许访问当前接口的角色列表，例如 ["admin"] 或 ["user", "admin"]。
        self.allowed_roles = allowed_roles

    def __call__(self, user: dict = Depends(get_current_user)):
        # 用户已认证但角色不匹配时返回 403，表示没有访问权限。
        if user["role"] not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Required roles: {self.allowed_roles}",
            )
        return user


# 预定义的 guard，供路由层通过 Depends(...) 复用。
admin_guard = Guard(["admin"])
user_guard = Guard(["user", "admin"])
