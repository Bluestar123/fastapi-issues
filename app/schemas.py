from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional


class IssueStatus(str, Enum):
    """issue 的状态枚举。

    继承 str 可以让枚举值在 JSON 响应中直接表现为字符串。
    """

    open = "open"
    closed = "closed"
    in_progress = "in_progress"


class IssuePriority(str, Enum):
    """issue 的优先级枚举。"""

    low = "low"
    medium = "medium"
    high = "high"


class IssueCreate(BaseModel):
    """创建 issue 时允许客户端提交的字段。"""

    # Field 用来声明校验规则，FastAPI 会自动把校验失败转换成 422 响应。
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=1000)

    # 默认优先级是 medium；创建时 status 固定由服务端设置为 open。
    priority: IssuePriority = Field(default=IssuePriority.medium)
    # status: IssueStatus = Field(default=IssueStatus.open)


class IssueUpdate(BaseModel):
    """更新 issue 时的请求体。

    所有字段都是 Optional，表示 PUT 接口支持局部更新。
    """

    title: Optional[str] = Field(default=None, min_length=3, max_length=100)
    description: Optional[str] = Field(
        default=None, min_length=5, max_length=1000)
    priority: Optional[IssuePriority] = None
    status: Optional[IssueStatus] = None


class IssueOut(BaseModel):
    """接口响应给客户端的 issue 结构。"""

    id: str
    title: str
    description: str
    priority: IssuePriority
    status: IssueStatus
