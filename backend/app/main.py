
from fastapi import FastAPI

app = FastAPI(
    title="AI Digital Footprint Analyzer",
    description="An intelligent platform for digital activity analysis.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Digital Footprint Analyzer API is running!",
        "status": "success",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "backend"
    }


@app.get("/about")
def about():
    return {
        "project": "AI Digital Footprint Analyzer",
        "purpose": "Analyze digital activity and provide useful insights",
        "technology": "Python + FastAPI"
    }
