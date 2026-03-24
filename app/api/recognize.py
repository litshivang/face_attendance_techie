from fastapi import APIRouter, UploadFile, File, Depends
import numpy as np
import cv2
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.services.face_service import FaceService
from app.core.response import success_response, error_response


router = APIRouter()
service = FaceService()


@router.post("/recognize")
async def recognize(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    image = cv2.imdecode(
        np.frombuffer(await file.read(), np.uint8),
        cv2.IMREAD_COLOR
    )
    employee = await service.recognize(db, image)
    if not employee:
        return success_response(
            "No match found",
            {"recognized": False}
        )

    return success_response(
        "Employee recognized",
        {
            "recognized": True,
            "employee_id": employee.employee_id,
            "name": employee.name
        }
    )
