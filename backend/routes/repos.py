from fastapi import APIRouter,Depends
from auth.deps import get_current_user
from db.mongp import users
import requests
router = APIRouter()

@router.get("/repos")
def get_repos(user=Depends(get_current_user)):
    # print(user["id"])
    db_user = users.find_one({"github_id": int(user["id"])})

    access_token = db_user["access_token"]
    api_url = "https://api.github.com/user/repos?per_page=100"
    print("token for repos : ",access_token)
    if access_token:
        headers = {
               "Authorization": f"Bearer {access_token}",
               "Accept": "application/vnd.github+json"
            }

        res = requests.get(api_url, headers=headers)
        if res.status_code == 200:
            return [
            {
                "name": r["name"],
                "full_name": r["full_name"],
                "private": r["private"],
                "url": r["html_url"],
                "default_branch": r["default_branch"]
            }
            for r in res.json()
        ]
        print(res.text)
    print("something not found")