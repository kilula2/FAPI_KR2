from fastapi import FastAPI, Cookie, Response
from typing import Optional
from itsdangerous import URLSafeTimedSerializer
import time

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
        timestamp = int(time.time())
        data = f"{user_id}.{timestamp}"
        token = serializer.dumps(data)
        response.set_cookie(key="session_token", value=token, httponly=True, max_age=300)
        return {"message": "Login successful"}
    return {"message": "Unauthorized"}

@app.get("/profile")
def get_profile(response: Response, session_token: Optional[str] = Cookie(None)):
    if session_token is None:
        return {"message": "Unauthorized"}
    
    try:
        data = serializer.loads(session_token)
        parts = data.split(".")
        user_id = parts[0]
        last_activity = int(parts[1])
    except:
        return {"message": "Invalid session"}
    
    current_time = int(time.time())
    time_passed = current_time - last_activity
    
    if time_passed > 300:
        return {"message": "Session expired"}
    
    if time_passed >= 180:
        new_timestamp = current_time
        new_data = f"{user_id}.{new_timestamp}"
        new_token = serializer.dumps(new_data)
        response.set_cookie(key="session_token", value=new_token, httponly=True, max_age=300)
    
    return {"user_id": user_id, "message": "Profile data"}