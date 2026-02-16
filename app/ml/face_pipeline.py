import cv2
import numpy as np
import onnxruntime as ort
from pathlib import Path


class FacePipeline:
    def __init__(self):
        # Resolve paths robustly (Windows-safe, reload-safe)
        app_dir = Path(__file__).resolve().parents[1]   # points to app/
        models_dir = app_dir / "models"

        prototxt_path = models_dir / "deploy.prototxt"
        caffemodel_path = models_dir / "res10_300x300_ssd_iter_140000.caffemodel"

        if not prototxt_path.exists():
            raise FileNotFoundError(f"Missing deploy.prototxt at {prototxt_path}")
        if not caffemodel_path.exists():
            raise FileNotFoundError(f"Missing caffemodel at {caffemodel_path}")

        self.detector = cv2.dnn.readNetFromCaffe(
            str(prototxt_path),
            str(caffemodel_path),
        )

        arcface_model_path = models_dir / "buffalo_l" / "glintr100.onnx"
        if not arcface_model_path.exists():
            raise RuntimeError(
                "ArcFace model missing. Startup model downloader did not run."
            )

        self.session = ort.InferenceSession(
            str(arcface_model_path),
            providers=["CPUExecutionProvider"],
        )

        self.in_name = self.session.get_inputs()[0].name
        self.out_name = self.session.get_outputs()[0].name

    def extract_embedding_strict(self, image: np.ndarray) -> np.ndarray:
        if image is None or image.size == 0:
            raise ValueError("Invalid image input")

        h, w = image.shape[:2]

        blob = cv2.dnn.blobFromImage(
            cv2.resize(image, (300, 300)),
            1.0,
            (300, 300),
            (104.0, 177.0, 123.0),
        )

        self.detector.setInput(blob)
        detections = self.detector.forward()

        faces = []
        for i in range(detections.shape[2]):
            confidence = float(detections[0, 0, i, 2])
            if confidence > 0.6:
                box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                faces.append(box.astype(int))

        if not faces:
            raise ValueError("No face detected")

        if len(faces) > 1:
            raise ValueError("Multiple faces detected")

        x1, y1, x2, y2 = faces[0]
        face = image[y1:y2, x1:x2]

        if face.size == 0:
            raise ValueError("Invalid face crop")

        face = cv2.resize(face, (112, 112))
        face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
        face = (face / 127.5 - 1.0).astype("float32")
        face = np.transpose(face, (2, 0, 1))[None, ...]

        embedding = self.session.run(
            [self.out_name],
            {self.in_name: face},
        )[0][0]

        return embedding / np.linalg.norm(embedding)
