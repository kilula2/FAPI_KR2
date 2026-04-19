from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/headers")
def get_headers(request: Request):
    user_agent = request.headers.get("user-agent")
    accept_language = request.headers.get("accept-language")
    return {"User-Agent": user_agent, "Accept-Language": accept_language}