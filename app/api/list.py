from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.services.face_service import FaceService
from app.core.response import success_response, error_response


router = APIRouter()
service = FaceService()


@router.get("/employees")
async def list_employees(
    db: AsyncSession = Depends(get_db),
):
    employees = await service.list_employees(db)
    return success_response(
        "Employees fetched",
        {
            "count": len(employees),
            "employees": employees
        }
    )