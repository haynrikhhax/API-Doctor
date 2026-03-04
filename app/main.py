from fastapi import FastAPI
from app.routes.analyze import router as analyze_router

app = FastAPI(title="API Doctor")

@app.get("/")
def read_root():
    return {"message": "Hello World"}

app.include_router(analyze_router)