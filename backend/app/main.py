from fastapi import FastAPI
from app.api.resume import router as resume_router

app = FastAPI(
    title="CareerForge AI",
    version="1.0.0"
)

app.include_router(
    resume_router,
    prefix="/resume",
    tags=["Resume"]
)

@app.get("/")
def root():
    return {
        "message": "CareerForge AI Backend Running"
    }