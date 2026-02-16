from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
import numpy as np
import cv2
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.services.face_service import FaceService

router = APIRouter()
service = FaceService()


@router.post("/enroll")
async def enroll(
    employee_id: str = Form(...),
    employee_name: str | None = Form(None),
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    if not file:
        raise HTTPException(status_code=400, detail="Image file is required")

    raw = await file.read()
    image = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)

    if image is None:
        raise HTTPException(status_code=400, detail="Invalid image format")

    try:
        await service.enroll(db, employee_id, employee_name, image)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {"status": "success", "message": "Employee enrolled"}
