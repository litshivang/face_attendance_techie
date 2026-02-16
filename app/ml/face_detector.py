from mtcnn import MTCNN
from typing import List, Tuple


class FaceDetector:
    def __init__(self) -> None:
        self._detector = MTCNN()

    def detect_all_faces(self, image) -> List[Tuple[int, int, int, int]]:
        results = self._detector.detect_faces(image)
        faces = []
        for r in results:
            x, y, w, h = r["box"]
            faces.append((x, y, w, h))
        return faces
