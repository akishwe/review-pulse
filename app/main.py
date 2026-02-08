from fastapi import FastAPI
from app.api.endpoints import router as api_router

app = FastAPI(title="ReviewPulse")

# Include our routes
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "ReviewPulse API is running"}