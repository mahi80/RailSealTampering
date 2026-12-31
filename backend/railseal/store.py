import json
import sqlite3
from pathlib import Path

from railseal.schemas import InspectionResult


class InspectionStore:
    """Local prototype metadata store. Production requires approved encrypted storage."""

    def __init__(self, database_path: str) -> None:
        self.database_path = database_path
        Path(database_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS inspections (
                    inspection_id TEXT PRIMARY KEY,
                    created_at TEXT NOT NULL,
                    image_sha256 TEXT NOT NULL,
                    review_status TEXT NOT NULL,
                    result_json TEXT NOT NULL
                )
                """
            )

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        return connection

    def save(self, result: InspectionResult) -> None:
        payload = result.model_dump(mode="json")
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO inspections
                    (inspection_id, created_at, image_sha256, review_status, result_json)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    result.inspection_id,
                    result.created_at.isoformat(),
                    result.image_sha256,
                    result.review_status.value,
                    json.dumps(payload, separators=(",", ":")),
                ),
            )

    def get(self, inspection_id: str) -> InspectionResult | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT result_json FROM inspections WHERE inspection_id = ?",
                (inspection_id,),
            ).fetchone()
        if row is None:
            return None
        return InspectionResult.model_validate_json(row["result_json"])
