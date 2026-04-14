from fastapi import Depends, APIRouter
from auth.deps import get_current_user
from db.mongp import projects
from datetime import datetime
router = APIRouter()

@router.post("/create-project")
def create_project(data:dict, user=Depends(get_current_user)):
     new_project = {
          "user_id": user["id"],
          "project_name": data["project_name"],
          "repo_url" : data["repo_url"],
          "repo_name": data["repo_name"],
          "clone_status": "not_cloned",
          "clone_path": None,
          "last_cloned_at": None,
          "created_at" : str(datetime.utcnow())
     }

     projects.insert_one(new_project)
     return {"msg": "Project created"}

@router.get("/projects")
def get_projects(user=Depends(get_current_user)):
     user_projects = list(projects.find({"user_id": str(user["id"])}))
     for project in user_projects:
        project["_id"] = str(project["_id"])

     return user_projects
     