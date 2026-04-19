from fastapi import FastAPI, Request, Response
from datetime import datetime

app = FastAPI()

@app.get("/headers")
def get_headers(request: Request):
    user_agent = request.headers.get("user-agent")
    accept_language = request.headers.get("accept-language")
    return {"User-Agent": user_agent, "Accept-Language": accept_language}

@app.get("/info")
def get_info(request: Request, response: Response):
    user_agent = request.headers.get("user-agent")
    accept_language = request.headers.get("accept-language")
    response.headers["X-Server-Time"] = datetime.now().isoformat()
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": user_agent,
            "Accept-Language": accept_language
        }
    }