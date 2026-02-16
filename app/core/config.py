from pydantic_settings import BaseSettings
from pathlib import Path
import os


class Settings(BaseSettings):
    # DATABASE_URL: str     # DEV
    DATABASE_URL: str = os.getenv("DATABASE_URL")  # PROD

    MODEL_PATH: Path = Path("model/buffalo_l/glintr100.onnx")
    IMAGE_UPLOAD_DIR: Path = Path("uploads")

    RECOGNITION_THRESHOLD: float = 0.45
    MIN_FACE_SIZE: int = 50
    MIN_SHARPNESS: float = 25.0

    class Config:
        env_file = ".env"


settings = Settings()
settings.IMAGE_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


