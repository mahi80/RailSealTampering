from pathlib import Path
from PIL import Image
from railseal.schemas import Detection


class SealDetector:
    """Optional YOLO adapter. Returns no detections when weights are unavailable."""

    def __init__(self, model_path: str | None = None) -> None:
        self.model_path = Path(model_path) if model_path else None
        self._model = None
        self.status = "not_configured"
        if self.model_path and self.model_path.is_file():
            try:
                from ultralytics import YOLO
                self._model = YOLO(str(self.model_path))
                self.status = "ready"
            except ImportError:
                self.status = "dependency_missing"
            except Exception:
                self.status = "model_load_failed"

    def predict(self, image: Image.Image) -> list[Detection]:
        if self._model is None:
            return []
        try:
            results = self._model.predict(image, verbose=False, conf=0.25)
            output: list[Detection] = []
            for result in results:
                if result.boxes is None:
                    continue
                for box in result.boxes:
                    cls_id = int(box.cls[0].item())
                    output.append(Detection(
                        label=str(result.names.get(cls_id, "seal")),
                        confidence=float(box.conf[0].item()),
                        bbox_xyxy=[int(v) for v in box.xyxy[0].tolist()],
                    ))
            return output
        except Exception:
            self.status = "inference_error"
            return []
