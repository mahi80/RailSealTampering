from hashlib import sha256
from io import BytesIO
from uuid import uuid4

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError

from railseal.config import get_settings
from railseal.schemas import InspectionResult
from railseal.store import InspectionStore
from railseal.vision.detector import SealDetector
from railseal.vision.ocr import IdentifierReader

settings = get_settings()
app = FastAPI(
    title="RailSeal Inspection API",
    version="0.1.0",
    description="Human-reviewed freight seal inspection feasibility prototype.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)
detector = SealDetector(settings.model_path)
reader = IdentifierReader(settings.ocr_enabled)
store = InspectionStore(settings.database_path)


def normalize_identifier(value: str) -> str:
    return "".join(value.split()).casefold()


def select_ocr_image(image: Image.Image, detections: list) -> tuple[Image.Image, str]:
    """Crop the highest-confidence detected seal; fall back explicitly to full image."""
    if not detections:
        return image, "full_image_fallback"
    detection = max(detections, key=lambda item: item.confidence)
    x1, y1, x2, y2 = detection.bbox_xyxy
    padding_x = max(4, int((x2 - x1) * 0.08))
    padding_y = max(4, int((y2 - y1) * 0.08))
    left = max(0, x1 - padding_x)
    top = max(0, y1 - padding_y)
    right = min(image.width, x2 + padding_x)
    bottom = min(image.height, y2 + padding_y)
    if right <= left or bottom <= top:
        return image, "full_image_fallback"
    return image.crop((left, top, right, bottom)), "seal_crop"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "environment": settings.app_env}


@app.get("/v1/capabilities")
def capabilities() -> dict[str, str | bool]:
    return {
        "seal_detector": detector.status,
        "ocr": reader.status,
        "model_weights_loaded": detector.status == "ready",
        "persistent_metadata": True,
        "operational_decision_support": False,
    }


@app.post("/v1/inspections", response_model=InspectionResult)
async def create_inspection(
    image: UploadFile = File(...),
    expected_identifier: str | None = Form(default=None),
) -> InspectionResult:
    if image.content_type not in {"image/jpeg", "image/png", "image/webp"}:
        raise HTTPException(status_code=415, detail="Upload JPEG, PNG, or WebP.")
    raw = await image.read(settings.max_upload_mb * 1024 * 1024 + 1)
    if len(raw) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Image exceeds upload limit.")
    try:
        with Image.open(BytesIO(raw)) as probe:
            probe.verify()
        pil_image = Image.open(BytesIO(raw)).convert("RGB")
        if pil_image.width * pil_image.height > 24_000_000:
            raise HTTPException(status_code=413, detail="Image dimensions exceed safe limit.")
    except HTTPException:
        raise
    except (UnidentifiedImageError, OSError, ValueError):
        raise HTTPException(status_code=400, detail="Image file is invalid.") from None

    detections = detector.predict(pil_image)
    ocr_image, ocr_source = select_ocr_image(pil_image, detections)
    observed = reader.read(ocr_image)
    flags: list[str] = []
    if detector.status != "ready":
        flags.append("detector_not_ready_no_model_prediction")
    if not detections:
        flags.append("seal_not_detected_or_detector_unavailable")
    if observed is None:
        flags.append("identifier_unavailable_or_ocr_disabled")
    match = None
    if expected_identifier and observed:
        match = normalize_identifier(expected_identifier) == normalize_identifier(observed)
        if not match:
            flags.append("identifier_mismatch_requires_human_review")
    result = InspectionResult(
        inspection_id=str(uuid4()),
        image_sha256=sha256(raw).hexdigest(),
        image_width=pil_image.width,
        image_height=pil_image.height,
        detector_status=detector.status,
        detections=detections,
        ocr_status=reader.status,
        ocr_source=ocr_source,
        observed_identifier=observed,
        expected_identifier_match=match,
        advisory_flags=flags,
    )
    store.save(result)
    return result


@app.get("/v1/inspections/{inspection_id}", response_model=InspectionResult)
def get_inspection(inspection_id: str) -> InspectionResult:
    result = store.get(inspection_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Inspection not found.")
    return result
