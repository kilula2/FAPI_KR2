from fastapi import FastAPI, Cookie, Response
from typing import Optional
from itsdangerous import URLSafeTimedSerializer
import uuid

app = FastAPI()

SECRET_KEY = "mysecretkey123"
serializer = URLSafeTimedSerializer(SECRET_KEY)

users = {
    "user123": {"password": "password123", "user_id": "550e8400-e29b-41d4-a716-446655440000"}
}

@app.post("/login")
def login(response: Response, username: str, password: str):
    if username in users and users[username]["password"] == password:
        user_id = users[username]["user_id"]
        token = serializer.dumps(user_id)
        response.set_cookie(key="session_token", value=token, httponly=True)
        return {"message": "Login successful"}
    return {"message": "Unauthorized"}

@app.get("/profile")
def get_profile(session_token: Optional[str] = Cookie(None)):
    if session_token is None:
        return {"message": "Unauthorized"}
    try:
        user_id = serializer.loads(session_token)
        return {"user_id": user_id, "message": "Profile data"}
    except:
        return {"message": "Unauthorized"}