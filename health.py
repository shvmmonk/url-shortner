from fastapi import FastAPI

app = FastAPI(
    title="linkPulse",
    description="URL shortening and Analytics backend",
    version="1.0.0"
)

@app.get("/health")
def health():
    return {
    "status": "healthy",
    "service": app.title,
    "version": app.version
}
    