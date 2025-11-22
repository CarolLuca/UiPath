import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import Base, engine
from app.routers import chat, health, news, workbooks

# Create tables on startup for local dev.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Equity Research Workspace", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(chat.router)
app.include_router(workbooks.router)
app.include_router(news.router)


@app.get("/")
def root():
    return {"message": "Equity Research Workspace backend is running"}


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

