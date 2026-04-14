from fastapi import APIRouter, Request, Depends
from fastapi.responses import RedirectResponse
# from auth.oauth import oauth
from auth.deps import get_current_user
from db.mongp import users
from auth.jwt_handler import create_token
import requests

router = APIRouter()

@router.get("/github/login")
def github_login():
   url = (
      "https://github.com/login/oauth/authorize"
      f"?client_id=Ov23liMZ6X2KaxowkYSC"
      "&scope=repo"
    #   f"&state={token}"
   )
   return RedirectResponse(url)

@router.get("/auth/github/callback")
def github_callback(code:str):
#    print("state : ", state)
    token_res = requests.post(
        "https://github.com/login/oauth/access_token",
        headers={"Accept": "application/json"},
        data={
            "client_id": "Ov23liMZ6X2KaxowkYSC",
            "client_secret": "a33beb727a8f27dbf1a7a0062edcd11ef79cd9dd",
            "code": code,
        },
    )

    access_token = token_res.json()["access_token"]

    # 2️⃣ access_token → user profile
    user_res = requests.get(
        "https://api.github.com/user",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    profile = user_res.json()

    user_data = {
        "github_id": profile["id"],
        "username": profile["login"],
        "avatar": profile["avatar_url"],
        "access_token": access_token
    }
    
    users.update_one(
        {"github_id": profile["id"]},
        {"$set": user_data},
        upsert=True
    )
    jwt_token = create_token({"id": str(profile["id"])})

    return RedirectResponse(
        f"http://localhost:5173/auth-success?token={jwt_token}"
    )
   


@router.get("/auth/me")
def get_me(user=Depends(get_current_user)):
    db_user = users.find_one({"github_id": int(user["id"])}, {"_id": 0})

    return db_user