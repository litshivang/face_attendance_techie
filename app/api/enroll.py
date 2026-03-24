from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
import numpy as np
import cv2
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.services.face_service import FaceService
from app.core.response import success_response, error_response
from typing import List

router = APIRouter()
service = FaceService()


@router.post("/enroll")
async def enroll(
    employee_id: str = Form(...),
    employee_name: str | None = Form(None),
    files: List[UploadFile] = File(...),
    db: AsyncSession = Depends(get_db),
):
    if not files:
        return error_response("At least one image is required", 400)

    embeddings = []

    for file in files:
        raw = await file.read()
        image = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)

        if image is None:
            continue

        try:
            emb = service.extract_embedding_for_enroll(image)
            embeddings.append(emb)
        except ValueError:
            continue

    if not embeddings:
        return error_response("No valid faces found in images", 400)

    avg_embedding = np.mean(embeddings, axis=0)
    avg_embedding /= np.linalg.norm(avg_embedding)

    try:
        await service.enroll_with_embedding(
            db,
            employee_id,
            employee_name,
            avg_embedding,
        )
    except ValueError as e:
        return error_response(str(e), 400)

    return success_response(
        "Employee enrolled successfully",
        {"images_processed": len(embeddings)}
    )
