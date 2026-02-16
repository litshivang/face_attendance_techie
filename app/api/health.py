from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check():
    return {
        "status": "Excellent",
        "message": "The Face Attendance API is up and running!"
    }
