# RailSealTampering

**Working title:** Low-Cost Digital Seal Inspection and Tamper-Evidence System for Railway Freight

> Early-stage concept repository. This is a feasibility and prototype workspace, not an approved Indian Railways solution, certified security device, or operational railway system.

## Problem hypothesis

Freight-wagon seal checks can be time-consuming and difficult to audit consistently across locations. A low-cost inspection workflow could help staff capture seal evidence, read identifiers, flag visible anomalies, and maintain a traceable inspection record.

The exact RailTech challenge statement, acceptance criteria, eligible seal types, operating conditions, and submission requirements must be confirmed against the official portal before this concept is treated as an application response.

## Proposed MVP

A camera-assisted, human-in-the-loop inspection system that captures seal images, localises the seal, reads an identifier where supported, compares it with an authorised expected record, and routes exceptions to a human reviewer.

**Important:** A camera cannot reliably prove that a seal is genuine or untampered under all conditions. The system reports evidence and uncertainty; it does not certify authenticity or make operational security decisions.

## Current prototype scaffold

- FastAPI health, capability and image-inspection endpoints.
- Optional YOLO detector adapter; no weights are bundled.
- Optional OCR adapter; disabled by default.
- Image type, upload-size and pixel-count checks.
- SHA-256 image digest in the inspection response.
- SQLite persistence for inspection metadata and an inspection lookup endpoint; original image bytes are not stored.
- OCR uses the detected seal crop when available and reports full-image fallback otherwise.
- Synthetic seal-like image and YOLO-label generator for plumbing tests only.
- API tests and GitHub Actions CI workflow.

See the [development guide](docs/DEVELOPMENT.md), [dataset schema](docs/DATASET_SCHEMA.md), [initial technical thoughts](docs/INITIAL_THOUGHTS.md), [Railway pilot concept proposal](docs/RAILWAY_PILOT_PROPOSAL.md), and [proposal submission checklist](docs/RAILWAY_SUBMISSION_CHECKLIST.md).

## Quick start

Requires Python 3.11+.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -e ".[dev]"
    uvicorn railseal.main:app --reload --app-dir backend

Open http://localhost:8000/docs.

Generate synthetic smoke-test data:

    python tools/generate_synthetic_dataset.py --count 100

Run checks:

    ruff check backend tools tests
    pytest -q

On Windows PowerShell, activate the environment with .venv\Scripts\Activate.ps1.

The generated images are artificial illustrations, not real railway seal data. They cannot support field-accuracy or tamper-detection claims.

## Architecture direction

- **Edge client:** Android-first inspection application; rugged handheld or fixed camera only after capture tests.
- **Vision:** seal detection/localisation, image-quality checks, OCR where applicable, conservative anomaly triage.
- **Backend:** FastAPI, with PostgreSQL and object storage planned for the persistence phase.
- **Audit:** append-only inspection events, role-based access, device/operator identity, evidence hashes and controlled corrections.
- **Operations:** offline queue, retry-safe sync, observability and model/version tracking.
- **Integration:** sponsor-approved sandbox/API only; no production railway integration is assumed.

## Three-prototype evaluation strategy

This repository is dedicated to the digital-seal concept. The broader RailTech exploration may compare it with two separate feasibility tracks:

- AI front-camera assistance for locomotives.
- Rail/weld defect-growth analytics.

Keep these as separate projects or isolated workstreams because their data, hardware, safety and domain-partner requirements differ.

## Engineering gates

1. Obtain and archive the official challenge statement and amendments.
2. Confirm seal types, inspection distance, camera constraints, lighting, throughput, offline needs and expected output.
3. Obtain permissioned representative images and ground-truth labels.
4. Build a data collection and annotation protocol before training.
5. Establish a baseline detector/OCR pipeline and human-review interface.
6. Validate on a held-out, site-separated dataset and then a supervised field pilot.
7. Do not connect to live railway systems or use predictions as the sole basis for security decisions.

## Status

**Stage:** prototype scaffold / feasibility planning  
**Implemented:** API skeleton, optional model adapters, synthetic-data generator, tests and CI configuration.  
**Not implemented:** trained model, persistent database/object storage, authentication, dashboard, offline mobile client, production audit store or railway integration.

## Disclaimer

This project is an independent prototype concept. It is not endorsed by Indian Railways, RDSO, or any government agency. All requirements, funding terms, technical standards and permissions must be verified from current official documents.
