from io import BytesIO
from PIL import Image
from fastapi.testclient import TestClient
from railseal.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_capabilities_are_explicit() -> None:
    response = client.get("/v1/capabilities")
    assert response.status_code == 200
    assert response.json()["operational_decision_support"] is False


def test_invalid_image_rejected() -> None:
    response = client.post("/v1/inspections",
                           files={"image": ("bad.jpg", b"not-image", "image/jpeg")})
    assert response.status_code == 400


def test_inspection_without_weights_is_advisory() -> None:
    buffer = BytesIO()
    Image.new("RGB", (64, 64), "white").save(buffer, format="JPEG")
    response = client.post("/v1/inspections",
                           files={"image": ("test.jpg", buffer.getvalue(), "image/jpeg")})
    assert response.status_code == 200
    body = response.json()
    assert body["review_status"] == "needs_review"
    assert body["detector_status"] != "ready"
    assert "does not establish seal authenticity" in body["disclaimer"]


def test_inspection_exposes_ocr_source_fallback() -> None:
    buffer = BytesIO()
    Image.new("RGB", (64, 64), "white").save(buffer, format="JPEG")
    response = client.post(
        "/v1/inspections",
        files={"image": ("test.jpg", buffer.getvalue(), "image/jpeg")},
    )
    assert response.status_code == 200
    assert response.json()["ocr_source"] == "full_image_fallback"


def test_inspection_can_be_retrieved_after_creation() -> None:
    buffer = BytesIO()
    Image.new("RGB", (64, 64), "white").save(buffer, format="JPEG")
    created = client.post(
        "/v1/inspections",
        files={"image": ("test.jpg", buffer.getvalue(), "image/jpeg")},
    )
    assert created.status_code == 200
    inspection_id = created.json()["inspection_id"]
    retrieved = client.get(f"/v1/inspections/{inspection_id}")
    assert retrieved.status_code == 200
    assert retrieved.json()["inspection_id"] == inspection_id
