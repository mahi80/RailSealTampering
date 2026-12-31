# Initial Technical Thoughts — RailSealTampering

**Status:** Initial hypothesis for feasibility review  
**Date:** 31 December 2026  
**Decision:** Proceed to discovery and controlled prototype planning; do not represent this as a compliant or field-ready railway security system.

## 1. Executive view

A camera-assisted digital seal inspection workflow is a plausible software-led starting point, provided the challenge is actually about inspecting/read-verifying freight seals and the railway sponsor confirms the seal types and operating envelope.

The strongest initial value proposition is not “AI proves tampering.” It is:

- capture repeatable, attributable inspection evidence;
- detect and localise a seal in an image;
- read a printed/engraved identifier when image quality and seal format permit;
- compare the observation with an authorised expected identifier/manifest;
- surface possible visual anomalies and uncertainty to a trained human;
- preserve an auditable chain of inspection events, including offline capture and later sync.

A seal-specific physical attack can be subtle or invisible to RGB cameras. Do not claim authenticity, anti-counterfeit verification, or tamper-proof detection without a challenge-defined seal technology and independent validation.

## 2. Critical discovery questions (must be answered before locking design)

### Challenge and operating context
1. What is the exact official challenge title, problem statement, version, closing date, and evaluation rubric?
2. Which seal types are in scope: bolt seals, cable seals, plastic indicative seals, electronic seals, RFID/NFC seals, QR/barcode seals, or a defined combination?
3. Is the task visual inspection, identifier capture, tamper detection, electronic seal interrogation, or end-to-end verification?
4. Where is inspection performed: loading point, yard, terminal, in transit, at destination, or all of these?
5. What is the required working distance, angle, inspection time per wagon, throughput, and mounting position?
6. What are the environmental constraints: day/night, rain, dust, vibration, glare, low light, occlusion, dirt, and motion?
7. Is there an authoritative expected-seal register/manifest and who is permitted to provide it?
8. What is the required decision: advisory flag, operator checklist, exception report, or a formal security decision?
9. What are the allowed devices, connectivity constraints, power constraints, and data-retention rules?
10. What railway IT/security interfaces and field permissions will be available?

### Seal-specific integrity
11. Does the seal have a unique serial number, QR/barcode, RFID/NFC chip, cryptographic challenge-response, or other machine-readable identity?
12. Is there a manufacturer-approved method to verify physical integrity or authenticity?
13. Can the sponsor provide known-good, damaged, substituted, duplicated, cut/repaired, obscured, and counterfeit examples under controlled conditions?
14. What constitutes a positive tamper label, and who adjudicates ambiguous cases?

**Gate:** No reliable detector or tamper metric can be specified until these questions are answered.

## 3. Proposed product scope

### MVP (software-first)
- Android inspection app with guided capture and image-quality feedback.
- Seal detector/localiser.
- OCR/barcode reader selected to match the confirmed seal format.
- Comparison with an authorised expected identifier, if such a source exists.
- Rules-based exception flags: not found, unreadable, identifier mismatch, duplicate identifier in the supplied manifest, low-confidence image, or operator-marked damage.
- Human confirmation/rejection with reason codes.
- Offline-first event queue and later synchronisation.
- Evidence bundle: original image, derived crop, timestamp, device/operator IDs, location when permitted, model/version, OCR output, confidence, human decision, and cryptographic content hash.

### Explicit non-goals for MVP
- No automatic declaration that a seal is authentic or tamper-proof.
- No sole reliance on AI for wagon release, detention, security clearance, or other operational decisions.
- No bypassing existing railway inspection procedures.
- No live integration with operational railway systems before sponsor approval.
- No facial recognition or collection of unnecessary personal data.
- No training on operational images without written data rights and approved handling.

## 4. Reference architecture

```text
[Android/Rugged Camera]
       |
       v
[Capture Guidance + Quality Gate]
       |
       v
[On-device Inference]
  |-- Seal detector/localiser
  |-- OCR / QR / barcode reader (seal-dependent)
  |-- Image-quality estimator
  |-- Conservative anomaly triage
       |
       v
[Operator Review + Expected-ID Comparison]
       |
       v
[Encrypted Offline Event Queue]
       |
       | network available
       v
[Authenticated Sync API - FastAPI]
       |
       +--> [PostgreSQL: users, devices, manifests, inspections]
       +--> [Object Storage: original images and crops]
       +--> [Append-only Audit Events / Hash Chain]
       +--> [Review Dashboard + Exception Workflow]
       |
       v
[Integration Adapter]
  - approved manifest/consignment source
  - approved railway identity/access system
  - approved reporting interface
```

### Suggested stack (subject to hardware and sponsor constraints)
- Mobile: Kotlin/Android initially; Flutter only if cross-platform delivery is a confirmed need.
- Edge inference: ONNX Runtime Mobile or TensorFlow Lite; benchmark on target device before choosing.
- Vision: PyTorch training; export to ONNX/TFLite; OpenCV for image processing.
- OCR: benchmark PaddleOCR / ML Kit / another candidate against actual seal typography and languages.
- API: Python + FastAPI, Pydantic, OpenAPI.
- Data: PostgreSQL; S3-compatible object storage; local encrypted SQLite queue.
- Dashboard: Next.js with role-based access.
- Auth: organisation-approved identity provider; short-lived tokens and device enrolment.
- Observability: structured logs, metrics, trace IDs, model/version and device telemetry.
- Delivery: Docker for backend; signed mobile builds; CI with dependency/security checks.

Do not select a detector/OCR model based on generic benchmark scores. Select based on seal-specific field data, latency, memory, licence, maintainability and target-device performance.

## 5. Data and annotation plan

### Required data strata
- Each supported seal family and manufacturer/model.
- Multiple serial-number fonts, layouts, colours and surface finishes.
- Known-good seals.
- Controlled damage examples approved by the domain expert.
- Missing, partially occluded, dirty, wet, scratched, reflective and low-light cases.
- Different camera sensors, focal lengths, distances, angles and lighting.
- Background negatives: wagon hardware, labels, hooks, cables, shadows and unrelated markings.
- Video clips only if motion capture is part of the confirmed operating scenario.

### Labels
- seal bounding box / polygon;
- seal family/type and manufacturer where known;
- serial number transcription and character-level uncertainty;
- QR/barcode payload and decode status, if present;
- image quality and capture-condition labels;
- condition labels defined by railway/domain experts;
- tamper label only where ground truth is established by controlled procedure;
- annotator, adjudicator, source, consent/permission and provenance metadata.

### Dataset controls
- Split by physical seal identity, capture session, site and time—not random adjacent frames—to prevent leakage.
- Keep a locked test set from a separate site or collection period.
- Include hard negatives and unknown seal types.
- Use two annotators plus expert adjudication for safety/security-relevant labels.
- Track class balance and confidence; report performance per seal family and condition.
- Maintain consent, ownership, retention, access and deletion records.
- Synthetic augmentation may supplement but must not replace representative field data.

### Initial data target (planning assumption, not a requirement)
For a first feasibility baseline: 1,500–3,000 labelled images across at least 3–5 seal variants and varied conditions, plus a separate held-out set. This is only enough to test pipeline feasibility; it is not sufficient evidence for operational deployment. Tamper examples may be scarce and must be generated/labelled under expert-controlled procedures.

## 6. Prototype plan

### Prototype A — Capture, detection and identifier reading
Goal: prove reliable capture guidance, seal localisation and serial/QR reading on a defined seal family.

Deliverables:
- Android capture app;
- detector and image-quality gate;
- OCR/barcode pipeline;
- review screen with confidence and crop;
- offline storage.

### Prototype B — Integrity evidence and exception workflow
Goal: test whether available visual or electronic seal features can support useful exception flags.

Deliverables:
- confirmed seal-specific rule/model;
- expected-ID comparison;
- duplicate/mismatch/not-found/unreadable cases;
- human review and reason codes;
- auditable evidence record.

This prototype must not label a seal “tampered” unless the challenge definition and ground-truth protocol support that conclusion.

### Prototype C — Field-ready integration demonstrator
Goal: demonstrate device management, secure sync, reporting and an approved test integration.

Deliverables:
- authenticated backend and role model;
- encrypted offline queue and retry-safe sync;
- evidence object store and audit chain;
- dashboard and export;
- integration adapter using a sponsor-provided sandbox/API or agreed file exchange;
- deployment and support documentation.

### Prototype comparison
Evaluate all three on: operational usefulness, false alarm burden, missed-event risk, robustness, time per inspection, device cost, offline reliability, integration effort, data availability and total cost of ownership.

## 7. Preliminary bill of materials (BOM)

Indicative India planning ranges only; not vendor quotes. Final selection depends on challenge specification.

| Item | Quantity | Indicative range (INR) | Notes |
|---|---:|---:|---|
| Android rugged handheld / test phone | 2 | 50,000–1,20,000 | One primary, one comparison/spare |
| External autofocus camera / lens kit | 1–2 | 25,000–80,000 | Only if phone camera fails distance/lighting tests |
| LED illumination / diffuser | 2 | 8,000–25,000 | Controlled capture; avoid glare |
| Tripod / clamp / protective housing | 2 | 8,000–25,000 | Fixed capture test and handheld mount |
| Power banks / chargers / cables | 2 sets | 5,000–12,000 | Field endurance |
| Edge AI device (optional) | 1 | 45,000–1,20,000 | Only if on-device phone inference is insufficient |
| Test seals and controlled samples | set | 20,000–75,000 | Must be obtained lawfully with expert-defined states |
| Calibration target / scale / props | set | 5,000–15,000 | Repeatable image capture |
| PPE / field safety / cases | set | 8,000–20,000 | Subject to site rules |
| Miscellaneous / spares | — | 10,000–25,000 | Contingency |

**Estimated hardware prototype envelope:** approximately ₹1.8–5.0 lakh depending on whether an edge device and external optics are needed. This excludes salaries, travel, cloud, taxes, field access and certification. Do not buy hardware before a camera/lighting feasibility test.

## 8. Preliminary project budget

A 16-week discovery-to-demonstrator budget for planning only:

| Cost head | Indicative INR |
|---|---:|
| AI/CV engineer (4 months allocation) | 4.0–6.0 lakh |
| Android/backend engineer (4 months allocation) | 3.5–5.5 lakh |
| QA/data/annotation support | 1.0–2.0 lakh |
| Railway domain / seal expert | 1.0–2.0 lakh |
| Hardware BOM | 1.8–5.0 lakh |
| Data collection, travel and controlled trials | 1.0–2.5 lakh |
| Cloud, devices, tooling and security review | 0.5–1.2 lakh |
| Contingency | 1.3–2.0 lakh |
| **Indicative total** | **14.1–26.2 lakh** |

This is a small feasibility demonstrator budget, not an estimate for a RailTech grant proposal or production deployment. A formal budget must map every line to the official challenge's eligible-cost rules and sponsor-provided facilities.

## 9. Validation metrics

Thresholds must be agreed with the challenge owner; the following are proposed engineering metrics, not official RailTech acceptance criteria.

### Vision and reading
- Seal detection precision, recall and mAP by seal family.
- OCR exact-match rate for complete serial numbers.
- Character error rate.
- QR/barcode decode rate, if applicable.
- False detections per 100 negative images.
- Performance by distance, angle, light, rain/dust, occlusion and camera model.

### Exception triage
- Recall on each explicitly defined exception class.
- False alert rate per 100 inspections.
- Unknown/out-of-distribution rejection rate.
- Calibration of confidence and abstention behaviour.
- Human override and adjudication rates.

### Operational
- Median and p95 time per inspection.
- Percentage of captures accepted on first attempt.
- Offline queue durability and sync success after reconnect.
- Duplicate/replayed event handling.
- Evidence integrity verification.
- Battery/runtime and thermal performance.
- Device crash rate and API availability.

### Security and audit
- Authentication and authorisation tests.
- Device enrolment/revocation.
- Encryption at rest/in transit.
- Audit event completeness and tamper-evidence verification.
- Threat modelling, dependency scanning, penetration testing and privacy review.

### Safety posture
The system remains advisory and human-reviewed until formal railway safety/security assessment and approval. A high model score alone does not authorise operational use.

## 10. Railway integration approach

Use a staged, least-privilege integration model:

1. **Standalone demo:** local synthetic manifest and local inspection records.
2. **Sponsor sandbox:** integrate only with documented test APIs or approved sample files.
3. **Supervised field pilot:** approved device, location, SOP, operator training and data governance.
4. **Operational integration:** only after sponsor acceptance, cyber-security review, safety assessment, procurement and formal approvals.

Potential integration objects (to be confirmed by sponsor):
- wagon/consignment reference;
- expected seal identifier and seal type;
- inspection location and timestamp;
- operator/device identity;
- image evidence reference;
- observed identifier and confidence;
- exception code and human disposition.

No assumptions are made about availability of FOIS, TMS, CRIS, freight manifest or any other production API. Use an adapter boundary so the core product is not coupled to an unconfirmed railway system.

## 11. Security, privacy and chain of custody

- TLS for transport and encryption at rest for local and server storage.
- Per-device identity, revocation and least privilege.
- No shared operator accounts.
- Immutable originals; derived images stored separately.
- Hash each evidence object and link event hashes in an append-only sequence.
- Server timestamps plus device clock status; record clock uncertainty.
- Corrections create new events; never silently overwrite original inspection evidence.
- Audit access to image viewing/export.
- Data minimisation: avoid faces, unrelated cargo contents and unnecessary personal information.
- Retention, legal hold, deletion and access policy set by railway sponsor.
- Threat model spoofed photos, replay, duplicate IDs, device theft, offline queue tampering, compromised operator account and model manipulation.

A hash chain makes later alteration detectable only under defined key/storage controls; it does not prove that the original photo depicts a genuine physical event.

## 12. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Exact challenge differs from our interpretation | Obtain official statement and written clarification first |
| No representative data | Secure sponsor/manufacturer samples and field collection permission |
| Visual tampering is not observable | Restrict claims; use electronic seal challenge-response if specified |
| Too few positive tamper examples | Controlled expert-generated test cases; report uncertainty |
| OCR fails on dirt/glare/angle | Capture guidance, illumination, multiple frames and human fallback |
| False alarms disrupt freight operations | Advisory workflow, measured false-alert budget and human adjudication |
| No railway API access | Standalone mode and replaceable integration adapters |
| Field access and safety constraints | Work through authorised railway partner and approved SOP |
| Hardware cost grows | Phone-first feasibility, purchase gates and benchmark before edge device |
| Data rights/security issues | Written data agreement, approved storage and access controls |

## 13. 16-week milestone plan

| Weeks | Milestone | Exit evidence |
|---|---|---|
| 1–2 | Challenge clarification and domain discovery | Official statement, requirements matrix, seal taxonomy, partner/data plan |
| 3–4 | Capture study and dataset protocol | Camera tests, annotation guide, permissioned initial dataset |
| 5–7 | Prototype A | Detection/OCR baseline, mobile capture, quality gate |
| 8–10 | Prototype B | Defined exception workflow, expected-ID comparison, human review |
| 11–13 | Prototype C | Backend, offline sync, audit evidence, dashboard, sandbox adapter |
| 14–15 | Validation | Held-out results, failure analysis, security and usability review |
| 16 | Go/no-go and proposal pack | Demonstrator, budget, risk register, test report and submission draft |

**Gate reviews:** Do not proceed to paid hardware/field activity until the previous stage has evidence and the relevant approvals.

## 14. Initial proposal outline (not submitted)

1. Challenge understanding — quote the official problem statement verbatim once obtained.
2. Existing workflow and quantified pain points — validated with railway users.
3. Proposed solution and operating workflow.
4. Seal types and exact tamper/exception taxonomy.
5. System architecture and edge/cloud split.
6. Data acquisition, provenance, privacy and annotation.
7. Prototype stages and deliverables.
8. Validation methodology and acceptance thresholds agreed with Railways.
9. Hardware and software BOM.
10. Project team, railway/seal manufacturing partners and responsibilities.
11. Milestone plan and itemised eligible budget.
12. Cybersecurity, safety, field-trial and data-governance plan.
13. Deployment, maintenance, training and scale-up plan.
14. IP ownership, licensing, source-code escrow and support obligations — to be aligned with official policy.
15. Risks, dependencies and open questions.

## 15. Immediate backlog

### P0 — Before implementation
- [ ] Obtain official live challenge page and downloadable specification.
- [ ] Confirm challenge status, deadline, eligibility and submission format.
- [ ] Confirm seal type(s), expected inspection distance and lighting conditions.
- [ ] Identify railway sponsor/contact and approved field-trial route.
- [ ] Identify seal manufacturer or security-domain expert.
- [ ] Confirm data rights, security classification and hosting constraints.

### P1 — Feasibility
- [ ] Draft requirements traceability matrix.
- [ ] Create image capture protocol and annotation schema.
- [ ] Obtain permissioned sample seals and images.
- [ ] Benchmark smartphone cameras and lighting.
- [ ] Implement a small detector/OCR proof of concept.
- [ ] Define exception taxonomy with expert adjudication.
- [ ] Create a synthetic manifest and inspection-event schema.

### P2 — Demonstrator
- [ ] Android capture application and encrypted offline queue.
- [ ] Detection/OCR inference and quality gate.
- [ ] Human review and exception dashboard.
- [ ] FastAPI, PostgreSQL and evidence object store.
- [ ] Append-only audit and evidence hash verification.
- [ ] Integration adapter and test sandbox.
- [ ] Held-out evaluation and security test report.

## 16. Go/no-go criteria

Proceed to a formal RailTech proposal only if all of the following are true:

- The official challenge is live and the problem statement matches the proposed scope.
- A railway stakeholder confirms the intended seal type and inspection workflow.
- Representative, permissioned data and ground truth are available.
- The prototype meets challenge-agreed detection/reading and operational thresholds on held-out data.
- The human-review and failure/abstention path is acceptable.
- A viable hardware/domain partner and supervised trial route exist.
- Budget and deliverables comply with the current official funding rules.

**Current recommendation:** GO for discovery and a low-cost software feasibility prototype. HOLD any claim of tamper detection, production readiness, procurement, or grant eligibility until the official specification and domain evidence are obtained.
