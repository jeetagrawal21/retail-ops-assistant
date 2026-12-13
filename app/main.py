from fastapi import FastAPI
from app.routers.incidents import router as incident_router
# Create our FastAPI application
app = FastAPI(
    title="RetailOps AI",
    description="AI-powered retail operations assistant",
    version="1.0.0"
)

app.include_router(incident_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to RetailOps AI!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "RetailOps AI"
    }