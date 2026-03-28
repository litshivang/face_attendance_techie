import numpy as np
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.domain.employee import Employee
from app.infrastructure.repositories import EmployeeRepository
from app.ml.face_pipeline import FacePipeline
from app.core.config import settings


class FaceService:
    def __init__(self) -> None:
        self._repo = EmployeeRepository()
        self._pipeline: FacePipeline | None = None

    def _get_pipeline(self) -> FacePipeline:
        if self._pipeline is None:
            self._pipeline = FacePipeline()
        return self._pipeline

    async def enroll(
        self,
        db: AsyncSession,
        employee_id: str,
        employee_name: str | None,
        image: np.ndarray,
    ) -> None:
        existing = await self._repo.get_by_id(db, employee_id)
        if existing:
            raise ValueError(
                f"Employee with id '{employee_id}' already exists. Use /update."
            )

        pipeline = self._get_pipeline()
        embedding = pipeline.extract_embedding_strict(image).astype(np.float32)
        embedding /= np.linalg.norm(embedding)

        employee = Employee(
            employee_id=employee_id,
            name=employee_name,
            embedding=embedding.tobytes(),
        )

        await self._repo.add(db, employee)
        await db.commit()

    async def recognize(
        self,
        db: AsyncSession,
        image: np.ndarray,
    ) -> Employee | None:
        pipeline = self._get_pipeline()
        query_embedding = pipeline.extract_embedding_strict(image).astype(np.float32)
        query_embedding /= np.linalg.norm(query_embedding)

        result = await db.execute(select(Employee))
        employees = result.scalars().all()

        if not employees:
            return None

        stored_embeddings = np.array(
            [
                np.frombuffer(emp.embedding, dtype=np.float32)
                / np.linalg.norm(np.frombuffer(emp.embedding, dtype=np.float32))
                for emp in employees
            ],
            dtype=np.float32,
        )

        scores = stored_embeddings @ query_embedding
        best_index = int(scores.argmax())

        if scores[best_index] < settings.RECOGNITION_THRESHOLD:
            return None

        return employees[best_index]

    async def update(
        self,
        db: AsyncSession,
        employee_id: str,
        name: str | None,
        image: np.ndarray,
    ) -> None:
        result = await db.execute(
            select(Employee).where(Employee.employee_id == employee_id)
        )
        employee = result.scalar_one_or_none()

        if employee is None:
            raise ValueError("Employee not found")

        pipeline = self._get_pipeline()
        new_embedding = pipeline.extract_embedding_strict(image).astype(np.float32)
        new_embedding /= np.linalg.norm(new_embedding)

        old_embedding = np.frombuffer(employee.embedding, dtype=np.float32)
        old_embedding /= np.linalg.norm(old_embedding)

        similarity = float(old_embedding @ new_embedding)
        if similarity < settings.RECOGNITION_THRESHOLD:
            raise ValueError("Face mismatch. Update not allowed")

        employee.embedding = new_embedding.tobytes()
        if name:
            employee.name = name

        await db.commit()

    async def delete(
        self,
        db: AsyncSession,
        employee_id: str,
    ) -> None:
        result = await db.execute(
            select(Employee).where(Employee.employee_id == employee_id)
        )
        employee = result.scalar_one_or_none()

        if employee is None:
            raise ValueError("Employee not found")

        await db.delete(employee)
        await db.commit()

    def _split_name(self, full_name: str | None):
        if not full_name:
            return None, None, None

        parts = full_name.strip().split()

        # 🔹 Remove employee code (TBxxxx / TB-xxxx)
        if parts and parts[0].startswith("TB"):
            parts = parts[1:]

        # 🔹 Remove dash
        if parts and parts[0] == "-":
            parts = parts[1:]

        if not parts:
            return None, None, None

        if len(parts) == 1:
            return parts[0], None, None
        elif len(parts) == 2:
            return parts[0], None, parts[1]
        else:
            return parts[0], parts[1], parts[-1]


    async def list_employees(self, db: AsyncSession):
        result = await db.execute(
            select(Employee.employee_id, Employee.name)
        )

        employees = []

        for row in result.all():
            first, middle, last = self._split_name(row.name)

            employees.append({
                "id": row.employee_id,
                "firstName": first,
                "middleName": middle,
                "lastName": last
            })

        return employees

    def extract_embedding_for_enroll(self, image: np.ndarray) -> np.ndarray:
        pipeline = self._get_pipeline()

        embedding = pipeline.extract_embedding_strict(image).astype(np.float32)
        embedding /= np.linalg.norm(embedding)

        return embedding


    async def enroll_with_embedding(
        self,
        db: AsyncSession,
        employee_id: str,
        employee_name: str | None,
        embedding: np.ndarray,
    ) -> None:
        existing = await self._repo.get_by_id(db, employee_id)
        if existing:
            raise ValueError(
                f"Employee with id '{employee_id}' already exists. Use /update."
            )

        employee = Employee(
            employee_id=employee_id,
            name=employee_name,
            embedding=embedding.tobytes(),
        )

        await self._repo.add(db, employee)
        await db.commit()