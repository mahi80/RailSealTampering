from datetime import UTC, datetime
from enum import StrEnum
from pydantic import BaseModel, Field


class ReviewStatus(StrEnum):
    NEEDS_REVIEW = "needs_review"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class Detection(BaseModel):
    label: str
    confidence: float = Field(ge=0, le=1)
    bbox_xyxy: list[int] = Field(min_length=4, max_length=4)


class InspectionResult(BaseModel):
    inspection_id: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    image_sha256: str
    image_width: int
    image_height: int
    detector_status: str
    detections: list[Detection] = []
    ocr_status: str
    ocr_source: str = "full_image_fallback"
    observed_identifier: str | None = None
    expected_identifier_match: bool | None = None
    review_status: ReviewStatus = ReviewStatus.NEEDS_REVIEW
    advisory_flags: list[str] = []
    disclaimer: str = (
        "Advisory prototype output only. This result does not establish seal authenticity "
        "or prove that tampering has or has not occurred."
    )
