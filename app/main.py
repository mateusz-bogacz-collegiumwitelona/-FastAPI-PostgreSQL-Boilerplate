from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_test():
    return {"message": "Hello World"}

