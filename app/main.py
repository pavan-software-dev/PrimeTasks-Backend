from fastapi import FastAPI
from app.core.database import Base, engine
from app.api.v1 import auth, tasks
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="PrimeTasks API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

# versioned APIs
app.include_router(auth.router, prefix="/api/v1")
app.include_router(tasks.router, prefix="/api/v1")


@app.get("/")
def home():
    logger.info("Root endpoint hit")
    return {
        "success": True,
        "message": "PrimeTasks API is running"
    }