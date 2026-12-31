import sqlite3
from datetime import UTC, datetime

from railseal.schemas import InspectionResult, ReviewStatus
from railseal.store import InspectionStore


def sample_result() -> InspectionResult:
    return InspectionResult(
        inspection_id="test-inspection-001",
        created_at=datetime.now(UTC),
        image_sha256="a" * 64,
        image_width=640,
        image_height=480,
        detector_status="not_configured",
        ocr_status="disabled",
    )


def test_store_round_trip(tmp_path) -> None:
    store = InspectionStore(str(tmp_path / "inspection.sqlite3"))
    expected = sample_result()
    store.save(expected)
    actual = store.get(expected.inspection_id)
    assert actual is not None
    assert actual.inspection_id == expected.inspection_id
    assert actual.image_sha256 == expected.image_sha256
    assert actual.review_status == ReviewStatus.NEEDS_REVIEW


def test_store_returns_none_for_unknown_id(tmp_path) -> None:
    store = InspectionStore(str(tmp_path / "inspection.sqlite3"))
    assert store.get("missing") is None


def test_store_keeps_image_bytes_out_of_database(tmp_path) -> None:
    path = tmp_path / "inspection.sqlite3"
    store = InspectionStore(str(path))
    store.save(sample_result())
    with sqlite3.connect(path) as connection:
        columns = [row[1] for row in connection.execute("PRAGMA table_info(inspections)")]
    assert "image_sha256" in columns
    assert "image_blob" not in columns
