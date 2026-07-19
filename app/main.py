from fastapi import FastAPI

from .routers import todos


app = FastAPI(title="FastAPI Starter", version="1.0.0")


app.include_router(todos.router)


@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}


@app.get("/health")
def health():
    return {"status": "ok"}
