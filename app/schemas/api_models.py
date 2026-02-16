from pydantic import BaseModel


class RecognizeResponse(BaseModel):
    recognized: bool
    employee_id: str | None = None
    name: str | None = None
