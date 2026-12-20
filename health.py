from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
import string
import secrets

from fastapi import HTTPException
from fastapi.responses import RedirectResponse

app = FastAPI(
    title="linkPulse",
    description="URL shortening and Analytics backend",
    version="1.0.0"
)

url_store = {}

class URLRequest(BaseModel):
    url: HttpUrl

@app.get("/health")
def health():
    return {
    "status": "healthy",
    "service": app.title,
    "version": app.version
}


def gen_short_code():
    ch = string.ascii_letters + string.digits
    code = ''.join(secrets.choice(ch) for _ in range(6))
    return code



@app.post("/shorten")
def shorten(request: URLRequest):
    short_code = gen_short_code()
    short_url = f"http://127.0.0.1:8000/{short_code}"

    url_store[short_code] = str(request.url) #mapping

    return {
        "original_url":str(request.url),
        "short_code":short_code,
        "short_url":short_url
    }



@app.get("/{short_code}")
def redirect_url(short_code:str):
    original_url = url_store.get(short_code)
    if original_url is None:
        raise HTTPException(status_code=404 , detail="Url not found")
    return RedirectResponse(url=original_url , status_code=302)
