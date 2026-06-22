from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas import IssueCreate, IssueUpdate, IssueOut, IssueStatus
import uuid
from app.storage import load_data, save_data
from app.guards.auth_guard import admin_guard, user_guard

router = APIRouter(prefix="/api/v1/issues",
                   tags=["issues"], dependencies=[Depends(user_guard)])


@router.get("/", response_model=list[IssueOut])
def get_issues():
    """retrieve all issues"""
    issues = load_data()
    return issues


@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED, dependencies=[Depends(admin_guard)])
def create_issue(issue: IssueCreate):
    """create a new issue"""
    issues = load_data()
    issue_id = str(uuid.uuid4())
    new_issue = {
        "id": issue_id,
        "title": issue.title,
        "description": issue.description,
        "priority": issue.priority,
        "status": IssueStatus.open,
    }
    issues.append(new_issue)
    save_data(issues)
    return new_issue


@router.get("/{issue_id}", response_model=IssueOut)
def get_issue(issue_id: str):
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.put("/{issue_id}", response_model=IssueOut, dependencies=[Depends(admin_guard)])
def update_issue(issue_id: str, issue: IssueUpdate):
    issues = load_data()
    for i, issue_in_list in enumerate(issues):
        if issue_in_list["id"] == issue_id:
            if issue.title is not None:
                issue_in_list["title"] = issue.title
            if issue.description is not None:
                issue_in_list["description"] = issue.description
            if issue.priority is not None:
                issue_in_list["priority"] = issue.priority
            if issue.status is not None:
                issue_in_list["status"] = issue.status
            issues[i] = issue_in_list
            save_data(issues)
            return issue_in_list
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(admin_guard)])
def delete_issue(issue_id: str):
    issues = load_data()
    for i, issue in enumerate(issues):
        if issue["id"] == issue_id:
            del issues[i]
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")
