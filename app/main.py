from fastapi import FastAPI
from app.database import engine
from app.models.client import Client, ProcessedEvent
from app.database import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mundo Invest API")

@app.get("/")
def health_check():
    return {"status": "ok"}