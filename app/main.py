from fastapi import FastAPI

app = FastAPI(title="FastAPI Starter", version="1.0.0")


@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}


@app.get("/health")
def health():
    return {"status": "ok"}
