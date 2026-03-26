from pydantic_settings import BaseSettings
from pathlib import Path
import os


class Settings(BaseSettings):
    # --- Database ---
    DATABASE_URL: str = os.getenv("DATABASE_URL")  # PROD

    # --- Model ---
    MODEL_PATH: Path = Path("model/buffalo_l/glintr100.onnx")
    IMAGE_UPLOAD_DIR: Path = Path("uploads")

    # --- Recognition ---
    RECOGNITION_THRESHOLD: float = 0.45
    MIN_FACE_SIZE: int = 50
    MIN_SHARPNESS: float = 25.0

    # --- Eureka (ADD THIS BLOCK HERE) ---
    EUREKA_SERVER: str = " http://103.251.215.11:9003/eureka"
    SERVICE_NAME: str = "fuzionhr-face-recognition"
    SERVICE_PORT: int = 6390 

    class Config:
        env_file = ".env"


settings = Settings()
settings.IMAGE_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
 