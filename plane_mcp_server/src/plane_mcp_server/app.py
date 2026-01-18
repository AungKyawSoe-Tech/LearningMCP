"""
Plane MCP Server - Project Management Integration
Provides MCP tools for interacting with Plane (open-source JIRA alternative)
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import httpx
import os
from datetime import datetime

app = FastAPI(
    title="Plane MCP Server",
    description="MCP server for Plane project management platform",
    version="0.1.0"
)

# Configuration
PLANE_API_URL = os.getenv("PLANE_API_URL", "http://localhost:3000/api")
PLANE_API_KEY = os.getenv("PLANE_API_KEY", "")

# Pydantic models
class IssueCreate(BaseModel):
    project_id: str
    name: str
    description: Optional[str] = ""
    priority: Optional[str] = "medium"
    state: Optional[str] = None
    assignee_ids: Optional[List[str]] = []

class IssueUpdate(BaseModel):
    issue_id: str
    name: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    state: Optional[str] = None
    assignee_ids: Optional[List[str]] = None

class IssueQuery(BaseModel):
    project_id: str
    state: Optional[str] = None
    priority: Optional[str] = None
    assignee_id: Optional[str] = None
    search: Optional[str] = None
    limit: int = Field(default=50, le=100)

class CommentCreate(BaseModel):
    issue_id: str
    comment: str

# Helper function for Plane API calls
async def plane_api_call(method: str, endpoint: str, data: Optional[Dict] = None):
    """Make authenticated API call to Plane"""
    headers = {
        "x-api-key": PLANE_API_KEY,
        "Content-Type": "application/json"
    }
    
    url = f"{PLANE_API_URL}{endpoint}"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            if method == "GET":
                response = await client.get(url, headers=headers)
            elif method == "POST":
                response = await client.post(url, headers=headers, json=data)
            elif method == "PATCH":
                response = await client.patch(url, headers=headers, json=data)
            elif method == "DELETE":
                response = await client.delete(url, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            response.raise_for_status()
            return response.json() if response.text else {}
        except httpx.HTTPError as e:
            raise HTTPException(status_code=500, detail=f"Plane API error: {str(e)}")

# MCP Tool Endpoints

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Plane MCP Server",
        "version": "0.1.0",
        "plane_configured": bool(PLANE_API_KEY)
    }

@app.post("/issues/list")
async def list_issues(query: IssueQuery):
    """
    MCP Tool: List Issues
    List issues from a Plane project with optional filtering
    """
    # Build query parameters
    params = {}
    if query.state:
        params["state"] = query.state
    if query.priority:
        params["priority"] = query.priority
    if query.assignee_id:
        params["assignee"] = query.assignee_id
    if query.search:
        params["search"] = query.search
    params["limit"] = query.limit
    
    # Construct query string
    query_str = "&".join([f"{k}={v}" for k, v in params.items()])
    endpoint = f"/v1/workspaces/{query.project_id}/issues/?{query_str}"
    
    issues = await plane_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "count": len(issues) if isinstance(issues, list) else 1,
        "issues": issues
    }

@app.post("/issues/create")
async def create_issue(issue: IssueCreate):
    """
    MCP Tool: Create Issue
    Create a new issue in Plane
    """
    data = {
        "name": issue.name,
        "description": issue.description,
        "priority": issue.priority,
        "project": issue.project_id
    }
    
    if issue.state:
        data["state"] = issue.state
    if issue.assignee_ids:
        data["assignees"] = issue.assignee_ids
    
    endpoint = f"/v1/workspaces/issues/"
    result = await plane_api_call("POST", endpoint, data)
    
    return {
        "status": "success",
        "message": "Issue created successfully",
        "issue": result
    }

@app.post("/issues/update")
async def update_issue(issue: IssueUpdate):
    """
    MCP Tool: Update Issue
    Update an existing issue in Plane
    """
    data = {}
    if issue.name:
        data["name"] = issue.name
    if issue.description:
        data["description"] = issue.description
    if issue.priority:
        data["priority"] = issue.priority
    if issue.state:
        data["state"] = issue.state
    if issue.assignee_ids:
        data["assignees"] = issue.assignee_ids
    
    endpoint = f"/v1/workspaces/issues/{issue.issue_id}/"
    result = await plane_api_call("PATCH", endpoint, data)
    
    return {
        "status": "success",
        "message": "Issue updated successfully",
        "issue": result
    }

@app.get("/issues/get/{issue_id}")
async def get_issue(issue_id: str):
    """
    MCP Tool: Get Issue
    Retrieve detailed information about a specific issue
    """
    endpoint = f"/v1/workspaces/issues/{issue_id}/"
    issue = await plane_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "issue": issue
    }

@app.post("/issues/comment")
async def add_comment(comment: CommentCreate):
    """
    MCP Tool: Add Comment
    Add a comment to an issue
    """
    data = {
        "comment": comment.comment,
        "issue": comment.issue_id
    }
    
    endpoint = f"/v1/workspaces/issues/{comment.issue_id}/comments/"
    result = await plane_api_call("POST", endpoint, data)
    
    return {
        "status": "success",
        "message": "Comment added successfully",
        "comment": result
    }

@app.get("/projects/list")
async def list_projects(workspace_slug: str = "default"):
    """
    MCP Tool: List Projects
    List all projects in a workspace
    """
    endpoint = f"/v1/workspaces/{workspace_slug}/projects/"
    projects = await plane_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "count": len(projects) if isinstance(projects, list) else 1,
        "projects": projects
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "9002"))
    uvicorn.run(app, host="0.0.0.0", port=port)
