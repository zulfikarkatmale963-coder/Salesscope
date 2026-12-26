from fastapi import FastAPI

app = FastAPI(title="SalesScope API")

@app.get("/")
def home():
    return {"message": "Hello SalesScope API"}

@app.get("/health")
def health():
    return {"status": "ok", "message": "SalesScope API is running"}