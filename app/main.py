from fastapi import FastAPI

app = FastAPI(title="Mundo Invest API")

@app.get("/")
def health_check():
    return {"status": "ok"}