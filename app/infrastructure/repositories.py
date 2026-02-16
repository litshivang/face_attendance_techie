from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.domain.employee import Employee


class EmployeeRepository:
    async def get_by_id(
        self,
        db: AsyncSession,
        employee_id: str
    ) -> Employee | None:
        result = await db.execute(
            select(Employee).where(Employee.employee_id == employee_id)
        )
        return result.scalar_one_or_none()

    async def add(
        self,
        db: AsyncSession,
        employee: Employee
    ) -> None:
        db.add(employee)
