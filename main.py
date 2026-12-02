from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "My Docker CD Application"
    }

@app.get("/health")
def health():
    return {
        "status": "Application is running"
    }