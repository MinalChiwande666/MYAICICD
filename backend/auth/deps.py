from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import jwt

security = HTTPBearer()

def get_current_user(token=Depends(security)):
    try:
        payload = jwt.decode(token.credentials, "minal@123", algorithms="HS256")
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    