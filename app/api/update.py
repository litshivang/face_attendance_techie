from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
import numpy as np
import cv2
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.services.face_service import FaceService
from app.core.response import success_response, error_response


router = APIRouter()
service = FaceService()


@router.post("/update")
async def update_employee(
    employee_id: str = Form(...),
    employee_name: str | None = Form(None),
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    raw = await file.read()
    image = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)

    if image is None:
        raise HTTPException(status_code=400, detail="Invalid image")

    try:
        await service.update(db, employee_id, employee_name, image)
    except ValueError as e:
        return error_response(str(e), 400)

    return success_response("Employee updated")
