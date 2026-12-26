from fastapi import FastAPI
from database import client

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Product Service is running"}


@app.get("/test-db")
def test_database():
    try:
        client.admin.command("ping")
        return {"message": "MongoDB connected successfully!"}

    except Exception as e:
        return {"error": str(e)}