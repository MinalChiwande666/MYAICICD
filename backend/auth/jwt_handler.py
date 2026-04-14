from jose import jwt,JWTError

def create_token(data):
    return jwt.encode(data, "minal@123", algorithm="HS256")

