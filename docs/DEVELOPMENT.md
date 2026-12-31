# Local development

## Prerequisites
- Python 3.11+
- Optional: Tesseract OCR executable for OCR experiments
- Optional: approved YOLO weights for detection experiments

## Setup
1. Create and activate a virtual environment.
2. Install development dependencies with pip install -e ".[dev]".
3. Copy .env.example to .env and adjust settings.
4. Start the API with uvicorn railseal.main:app --reload --app-dir backend.
5. Open the API docs at http://localhost:8000/docs.

## Generate synthetic smoke-test data
Run python tools/generate_synthetic_dataset.py --count 100.

The generated images are artificial illustrations for exercising file handling and annotation plumbing. They are not photographs of railway seals and cannot support real-world accuracy claims.

## Run tests
Run pytest -q and ruff check backend tools tests.

## Current limitations
- No trained detector weights are supplied.
- OCR is disabled by default and requires a separately installed OCR engine.
- Inspection metadata is persisted locally in SQLite; original image bytes are not stored. The local database is not production-hardened or encrypted by this prototype. User authentication, device identity, approved evidence object storage and production audit storage are not implemented yet.
- No railway system integration is present.
- All model output is advisory and requires human review.
