from fastapi import FastAPI

app = FastAPI(title="AI Data Engineering Platform - API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}
