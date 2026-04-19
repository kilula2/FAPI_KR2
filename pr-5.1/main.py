from fastapi import FastAPI, Cookie, Response
from typing import Optional
import uuid

app = FastAPI()

sessions = {}

@app.post("/login")
def login(response: Response, username: str, password: str):
    if username == "user123" and password == "password123":
        token = str(uuid.uuid4())
        sessions[token] = username
        response.set_cookie(key="session_token", value=token, httponly=True)
        return {"message": "Login successful"}
    return {"message": "Unauthorized"}

@app.get("/user")
def get_user(session_token: Optional[str] = Cookie(None)):
    if session_token is None or session_token not in sessions:
        return {"message": "Unauthorized"}
    return {"username": sessions[session_token], "message": "Profile data"}