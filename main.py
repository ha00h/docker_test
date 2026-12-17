# fastapi 기본 구조
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

# api 경로 추가
@app.get("/api")
def read_api():
    return {"message": "API is working"}