from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.services.face_service import FaceService
from app.core.response import success_response, error_response


router = APIRouter()
service = FaceService()


@router.delete("/delete/{employee_id}")
async def delete_employee(
    employee_id: str,
    db: AsyncSession = Depends(get_db),
):
    try:
        await service.delete(db, employee_id)
    except ValueError as exc:
        return error_response(str(exc), 404)

    return success_response(
        f"Employee {employee_id} deleted"
    )
