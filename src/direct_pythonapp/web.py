"""HTTP API for OpenShift (Deployment must stay running)."""

from fastapi import FastAPI

app = FastAPI(title="direct-pythonapp")

@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Hello from direct-pythonapp"}
