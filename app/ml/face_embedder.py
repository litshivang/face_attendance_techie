import numpy as np
import cv2
import onnxruntime as ort


class FaceEmbedder:
    def __init__(self, model_path: str) -> None:
        self._session = ort.InferenceSession(model_path)
        self._input = self._session.get_inputs()[0].name
        self._output = self._session.get_outputs()[0].name

    def embed(self, face) -> np.ndarray:
        face = cv2.resize(face, (112, 112))
        face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
        face = (face / 127.5 - 1.0).astype("float32")
        face = np.transpose(face, (2, 0, 1))[None, ...]

        embedding = self._session.run(
            [self._output],
            {self._input: face}
        )[0][0]

        return embedding / np.linalg.norm(embedding)
