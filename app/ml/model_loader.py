from pathlib import Path
import urllib.request

MODEL_URL = (
    "https://huggingface.co/LPDoctor/insightface/"
    "resolve/25226b4048397eb2adc0fa5a3c21f416005fc228/"
    "models/antelopev2/glintr100.onnx"
)

MODEL_PATH = Path("app/models/buffalo_l/glintr100.onnx")


def ensure_model_exists() -> None:
    if MODEL_PATH.exists():
        return

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    print("⬇️ Downloading ArcFace model (glintr100.onnx)...")
    urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    print("✅ ArcFace model downloaded successfully")
