from fastapi import FastAPI
import uvicorn
from app.database.session import engine, Base
from app.api.endpoints import documents, chat
from app.database.qdrant import init_qdrant

# Initialize DB models
Base.metadata.create_all(bind=engine)
init_qdrant()

app = FastAPI(
    title="Enterprise AI Operating System (AIOS)",
    description="API-first Enterprise AI Platform for RAG, Document Management, and Chat",
    version="1.0.0"
)

# Include Routers
app.include_router(documents.router, prefix="/documents", tags=["Documents"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Enterprise AI Operating System (AIOS) API"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
