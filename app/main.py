from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello Azure Deveops"}

@app.get("/health")
def health():
    return {"status": "ok"}