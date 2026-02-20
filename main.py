from fastapi import FastAPI
from routes.sos import router as sos_router

app = FastAPI()

app.include_router(sos_router)

@app.get("/")
def home():
    return {"message": "Backend is working"}