from fastapi import APIRouter, HTTPException, status, Depends
import uuid

from app.schemas import IssueCreate, IssueUpdate, IssueOut, IssueStatus
from app.storage import load_data, save_data
from app.guards.auth_guard import admin_guard, user_guard

# Issue 相关接口统一挂在 `/api/v1/issues` 下。
# dependencies=[Depends(user_guard)] 表示这个 router 下所有接口都要求 bearer token 有效，
# 且角色必须是 `user` 或 `admin`。
router = APIRouter(prefix="/api/v1/issues",
                   tags=["issues"], dependencies=[Depends(user_guard)])


@router.get("/", response_model=list[IssueOut])
def get_issues():
    """读取全部 issue。"""
    # 这里没有分页，直接把 JSON 文件中的列表全部返回。
    issues = load_data()
    return issues


@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED, dependencies=[Depends(admin_guard)])
def create_issue(issue: IssueCreate):
    """创建 issue。只有 admin 角色可以调用。"""
    issues = load_data()

    # 使用 UUID 作为 issue id，避免客户端自己传 id 导致冲突。
    issue_id = str(uuid.uuid4())
    new_issue = {
        "id": issue_id,
        "title": issue.title,
        "description": issue.description,
        "priority": issue.priority,
        "status": IssueStatus.open,
    }

    # 当前项目使用文件作为存储层：先追加到内存列表，再整体写回 JSON 文件。
    issues.append(new_issue)
    save_data(issues)
    return new_issue


@router.get("/{issue_id}", response_model=IssueOut)
def get_issue(issue_id: str):
    """按 id 查询单个 issue。"""
    issues = load_data()

    # 简单线性扫描 JSON 列表。数据量变大时，这里会是后续替换数据库/索引的地方。
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.put("/{issue_id}", response_model=IssueOut, dependencies=[Depends(admin_guard)])
def update_issue(issue_id: str, issue: IssueUpdate):
    """更新 issue。请求体里的字段都是可选字段，只更新传入的部分。"""
    issues = load_data()

    for i, issue_in_list in enumerate(issues):
        if issue_in_list["id"] == issue_id:
            # IssueUpdate 使用 Optional 字段，因此需要逐个判断是否传入。
            if issue.title is not None:
                issue_in_list["title"] = issue.title
            if issue.description is not None:
                issue_in_list["description"] = issue.description
            if issue.priority is not None:
                issue_in_list["priority"] = issue.priority
            if issue.status is not None:
                issue_in_list["status"] = issue.status

            # 替换列表中的旧对象，然后把完整列表写回磁盘。
            issues[i] = issue_in_list
            save_data(issues)
            return issue_in_list
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(admin_guard)])
def delete_issue(issue_id: str):
    """删除 issue。成功时返回 204，无响应体。"""
    issues = load_data()

    for i, issue in enumerate(issues):
        if issue["id"] == issue_id:
            del issues[i]
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")
