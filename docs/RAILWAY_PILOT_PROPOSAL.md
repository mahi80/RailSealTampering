# Low-Cost Digital Seal Detection for Goods
## Three-Stage Feasibility Demonstrator — Concept Proposal to Indian Railways

**Status:** Internal proposal draft — DO NOT SUBMIT YET  
**Working challenge title:** “Low-cost digital seal detection for goods”  
**Applicant:** [Applicant / organisation]  
**Contact:** [Name, email, phone]  
**Potential sponsor:** [Railway Board / RDSO / Zonal Railway / Division / nominated challenge authority]  
**Version:** 0.2 — 31 December 2026

> The challenge title is a working title from prior discussion. The official portal statement, reference number, eligibility, deadline, evaluation rubric and submission channel remain to be verified. This document is a proposal draft, not evidence of Railway approval or endorsement.

## 1. Executive summary

We propose a low-cost, camera-assisted digital workflow to support inspection and documentation of railway goods-wagon seals. The system will guide an authorised operator to capture a usable image, locate a seal, read its identifier where the seal format permits, compare the observation with an authorised expected record, and route exceptions for human review.

The core value proposition is **consistent evidence capture, identifier verification and traceable exception handling**. The system will not claim that an RGB camera can prove seal authenticity or detect every form of tampering. Any integrity assessment must be tied to the actual seal technology and independently adjudicated ground truth.

The programme will build and evaluate three feasibility prototypes before a formal proposal is submitted:
- **Prototype A:** capture, seal localisation and identifier reading;
- **Prototype B:** integrity evidence, expected-ID comparison and human exception workflow;
- **Prototype C:** secure offline-to-online integrated field demonstrator.

We request a railway technical/operational sponsor, clarification of the official challenge requirements, and permissioned representative samples before committing to a field pilot.

## 2. Problem and opportunity

Manual inspection can involve repeated visual checks and transcription of seal identifiers. Image quality, lighting, viewing angle, dirt, occlusion and fragmented records may make evidence capture and later comparison difficult. These are hypotheses to validate with railway staff, not assumptions that current procedures are deficient.

The proposed workflow may support:
1. repeatable and attributable evidence capture;
2. seal localisation and identifier reading;
3. comparison against an authorised expected record;
4. faster identification of unreadable or mismatched cases;
5. human-reviewed exception handling and audit retrieval.

## 3. Proposed solution and architecture

**Capture device:** Android handset or railway-approved rugged handheld with guided capture, framing and image-quality feedback.

**Edge vision:** compact detector to localise the seal; crop and image-quality checks; inference benchmarked on target devices.

**Identifier reading:** OCR for printed/engraved identifiers and QR/barcode decoding where supported. RFID/NFC/electronic-seal interrogation is out of scope unless the sponsor confirms those technologies and supplies an approved interface.

**Backend:** FastAPI service, PostgreSQL metadata store, object storage for approved evidence, append-only audit events and a replaceable integration adapter.

**Dashboard:** Next.js review queue for authorised users, exception disposition, evidence access and reporting.

**Security:** named user/device identity, least-privilege RBAC, encryption, managed keys, signed application/model releases, audit trails and controlled retention.

No production railway system integration is assumed. Start with synthetic/local records, then sponsor-approved sandbox or test-file exchange, and only later consider supervised field integration.

## 4. Three prototypes and exit gates

### Prototype A — Capture, detection and identifier reading
- Android capture workflow and image-quality feedback.
- Seal detector/localiser and crop generation.
- OCR and QR/barcode reader comparison on actual approved seal formats.
- Human-readable result, confidence and explicit unreadable/unknown outcomes.
- Dataset collection and baseline evaluation report.

**Exit gate:** repeatable capture, seal localisation and identifier-reading results on permissioned representative samples. Report by seal family, distance, angle, lighting and device. Synthetic images are for pipeline smoke tests only and cannot support field-accuracy claims.

### Prototype B — Integrity evidence and exception workflow
- Expected-versus-observed identifier comparison using an authorised test manifest.
- Missing, unreadable, mismatch and duplicate-identifier exception rules.
- Controlled visual-condition experiments only where ground truth is established.
- Human review, reason codes, operator override and traceable evidence record.
- False-alert and missed-exception analysis.

**Exit gate:** demonstrate the exception workflow on adjudicated examples. Do not label a seal “tampered” unless the challenge definition and seal-specific ground-truth protocol support that conclusion.

### Prototype C — Integrated field demonstrator
- Device enrolment, user roles and authenticated APIs.
- Encrypted offline event queue and retry-safe synchronisation.
- Backend persistence, evidence object store and append-only audit records.
- Review dashboard, export and operational monitoring.
- Sponsor-approved sandbox adapter or agreed test-file exchange.
- Deployment, recovery and security-test documentation.

**Exit gate:** supervised end-to-end demonstration in a controlled environment, with security tests, operator feedback and a limitations report.

## 5. Data and validation plan

Required data should include:
- each approved seal family/manufacturer/model;
- known-good examples and controlled, expert-adjudicated exception examples;
- different serial formats, fonts, surfaces and colours;
- varied distance, angle, lighting, rain, dust, glare, dirt and occlusion;
- negative images containing unrelated wagon hardware, labels, hooks, cables and shadows.

Labels should include seal bounding box/polygon, family/type, serial transcription, barcode payload where present, image conditions, adjudication status, annotator and provenance.

Split data by physical seal identity, capture session, site and time to avoid near-duplicate leakage. Keep a locked test set separate from training and tuning. Use two annotators and expert adjudication for security-relevant labels. No operational images may be used beyond the approved purpose or retained without written permission.

**Planning data target:** 1,500–3,000 labelled images across 3–5 seal variants plus a held-out set, subject to sponsor access. This is a feasibility baseline, not evidence of operational readiness.

## 6. Evaluation metrics

Thresholds must be agreed with the railway challenge owner. Candidate metrics:
- detection precision, recall and mAP by seal family;
- OCR exact-match rate and character error rate;
- QR/barcode decode rate where applicable;
- false detections per 100 negative images;
- exception-class recall, false-alert rate and unknown rejection rate;
- inspection time, first-capture acceptance and operator correction rate;
- offline queue durability, sync success and duplicate-event handling;
- evidence integrity verification, audit completeness and retrieval time;
- device battery, thermal behaviour, crash rate and inference latency.

Report performance by environmental condition and device. Synthetic data must never be included as proof of field accuracy.

## 7. Preliminary hardware BOM

Indicative India planning ranges, not vendor quotations:

| Item | Quantity | Indicative range |
|---|---:|---:|
| Android rugged handheld / test phone | 2 | ₹0.50–1.20 lakh |
| External autofocus camera/lens kit | 1–2 | ₹0.25–0.80 lakh |
| LED illumination/diffuser | 2 | ₹0.08–0.25 lakh |
| Tripod, clamp and protective housing | 2 | ₹0.08–0.25 lakh |
| Power banks, chargers and cables | 2 sets | ₹0.05–0.12 lakh |
| Optional edge AI device | 1 | ₹0.45–1.20 lakh |
| Test seals and controlled samples | Set | ₹0.20–0.75 lakh |
| Calibration target, PPE and spares | Set | ₹0.23–0.60 lakh |

**Hardware planning envelope:** approximately ₹1.8–5.0 lakh. Do not purchase optional optics or edge hardware until phone-camera and inference benchmarks prove they are needed. Samples must be lawfully obtained and approved by the domain owner.

## 8. Indicative 16-week demonstrator budget

Internal planning estimate: **₹14.1–26.2 lakh** for a small feasibility demonstrator. This is not a grant request, vendor quote, production estimate or financial commitment. It must be recalculated against official challenge eligibility and sponsor-provided facilities.

Cost heads:
- AI/CV engineering allocation: ₹4.0–6.0 lakh;
- Android/backend engineering allocation: ₹3.5–5.5 lakh;
- QA/data/annotation support: ₹1.0–2.0 lakh;
- railway domain/seal expert: ₹1.0–2.0 lakh;
- hardware: ₹1.8–5.0 lakh;
- data collection, travel and controlled trials: ₹1.0–2.5 lakh;
- cloud, tooling and security review: ₹0.5–1.2 lakh;
- contingency: ₹1.3–2.0 lakh.

## 9. 16-week milestone plan

| Weeks | Workstream | Exit evidence |
|---|---|---|
| 1–2 | Official challenge clarification and domain discovery | Confirmed scope, seal taxonomy, workflow and acceptance criteria |
| 3–4 | Data access, collection protocol and capture rig | Written permissions, data protocol and capture baseline |
| 5–8 | Prototype A | Detector/OCR baseline, capture app and test report |
| 9–11 | Prototype B | Exception workflow, human review and false-alert analysis |
| 12–14 | Prototype C | Secure sync, persistence, dashboard and sandbox/test-file integration |
| 15–16 | Integrated evaluation and proposal pack | End-to-end demo, security review, metrics, budget and go/no-go report |

The schedule begins only when the required sponsor access, data and approvals are available. No stage should bypass its safety, data or security gate.

## 10. Railway integration approach

1. Standalone demonstration with synthetic/local manifest.
2. Sponsor sandbox using documented test APIs or approved sample files.
3. Supervised field pilot with approved device, location, SOP, training and data governance.
4. Operational integration only after sponsor acceptance, cybersecurity review, safety assessment, procurement and formal approvals.

Potential data objects include wagon/consignment reference, expected seal identifier/type, inspection time/location, operator/device identity, evidence reference, observed identifier, confidence, exception code and human disposition.

No assumptions are made about FOIS, TMS, CRIS or any production API. Integration adapters will remain decoupled until the sponsor confirms the approved interface.

## 11. Cybersecurity, privacy and safety

- Organisation-approved identity provider, named users and device enrolment/revocation.
- Least-privilege RBAC and short-lived access tokens.
- TLS in transit and sponsor-approved encryption at rest.
- Managed secrets and keys; no embedded credentials.
- Encrypted offline queue and retry-safe sync.
- Immutable originals, evidence hashes and append-only audit events.
- Signed app/model releases, dependency scanning and vulnerability remediation.
- Access logging for evidence viewing/export.
- Data minimisation, retention/deletion rules and approved hosting.
- Threat model covering spoofed photos, replay, duplicate IDs, device theft, compromised accounts and model manipulation.

The system remains advisory and human-reviewed. It must not be the sole basis for wagon release, detention or security clearance and must not replace prescribed physical inspection.

## 12. Railway support requested

1. Share the official challenge statement, amendments, standards, eligibility and submission format.
2. Nominate an operational owner and technical point of contact.
3. Confirm eligible seal families and the current inspection workflow.
4. Approve controlled access to representative samples and a test location.
5. Define ground-truth and adjudication procedures.
6. Provide an authorised test manifest or sandbox interface if available.
7. Confirm security, privacy, retention, safety and integration requirements.
8. Jointly approve pilot acceptance thresholds.

## 13. Expected deliverables

- Three working feasibility prototypes and demonstration scripts.
- Dataset protocol, annotation guide and permission/provenance register.
- Model and OCR evaluation report, including failure cases.
- BOM, architecture and integration design.
- Security/threat-model and operational-risk report.
- 16-week milestone and budget report.
- Railway-ready proposal pack, revised to the official call.

## 14. Submission hold point

**Do not submit this proposal yet.** Submission is held until all three prototypes are built and evaluated, the official challenge details are verified, representative data is permissioned, and the final technical, security, budget and operational evidence is available. A separate explicit instruction is required before anything is sent to Railway Board, RDSO, a zonal railway or a challenge portal.

**Applicant:** [Applicant / organisation]  
**Authorised representative:** [Name / designation]  
**Date:** [Insert date]


## 15. Existing railway work and differentiation

The proposal must acknowledge **Project DRISHTI**, developed through Northeast Frontier Railway and IIT Guwahati/TIH. Public project information describes high-speed cameras, intelligent lighting and AI to inspect passing freight wagons, identify wagon numbers, and check doors, locks and seals; the project site reports inauguration in September 2026 and operational reporting. This is directly adjacent to the challenge and means a generic “AI camera checks freight seals” pitch would not be sufficiently differentiated.

Our proposed feasibility work should therefore be positioned as a **low-cost, portable, operator-led inspection and evidence workflow**, only if the railway sponsor confirms this fills a distinct gap. Candidate differentiators to validate—not assume—are:
- handheld/phone-first inspection at loading/unloading points without a fixed wayside installation;
- use at locations or for wagon/seal types not covered by an existing fixed-camera system;
- low-cost guided close-up capture, serial/QR reading and comparison with an authorised expected record;
- offline-first inspection and later sync for locations with weak connectivity;
- interoperable evidence and exception records that complement, rather than duplicate or replace, existing railway systems.

Before committing to the differentiators, request a technical briefing on DRISHTI's supported seal families, operating envelope, coverage, data interfaces, costs, false-alert profile and deployment gaps. Do not claim superiority over DRISHTI without comparative test data.

References for landscape review:
- Project DRISHTI information from IIT Guwahati Technology Innovation Hub: https://iitgdrishti.in/en
- IIT Guwahati Technology Innovation Hub: https://www.iitgtidf.com/
- Indian Railways RailTech Policy announcement (PIB): https://www.pib.gov.in/PressReleasePage.aspx?PRID=2233083&lang=1&reg=3
- Government of India parliamentary answer describing RailTech funding terms: https://sansad.in/getFile/annex/270/AU3315_FWTGmG.pdf?source=pqars

## 16. RailTech Policy funding context

The RailTech Policy is described in the Government of India parliamentary answer as providing support on a 50:50 cost-sharing basis, with a maximum grant of ₹3 crore for prototype development and trials and scale-up support up to five times the initial grant, subject to a ₹10 crore ceiling. These are policy ceilings, **not an entitlement or an approval**. Eligibility, cost-share treatment, eligible expenses, milestone releases and the current portal rules must be checked against the live official policy and challenge page before any application.

The internal ₹14.1–26.2 lakh demonstrator estimate in this document is our feasibility planning envelope. It is not a request for the maximum policy grant and must not be represented as a confirmed eligible budget.
