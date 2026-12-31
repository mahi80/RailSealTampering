"use client";

import { ChangeEvent, useState } from "react";

type Result = {
  inspection_id: string;
  detector_status: string;
  ocr_status: string;\n  ocr_source: string;
  observed_identifier: string | null;
  expected_identifier_match: boolean | null;
  advisory_flags: string[];
  disclaimer: string;
};

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export default function Home() {
  const [file, setFile] = useState<File | null>(null);
  const [expected, setExpected] = useState("");
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  function chooseFile(event: ChangeEvent<HTMLInputElement>) {
    setFile(event.target.files?.[0] ?? null);
    setResult(null);
    setError("");
  }

  async function inspect() {
    if (!file) return;
    setBusy(true);
    setError("");
    setResult(null);
    try {
      const body = new FormData();
      body.append("image", file);
      if (expected.trim()) body.append("expected_identifier", expected.trim());
      const response = await fetch(`${API_BASE}/v1/inspections`, { method: "POST", body });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.detail ?? "Inspection request failed");
      setResult(payload as Result);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to reach the inspection API");
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="shell">
      <header className="topbar">
        <div className="brand"><span className="mark">RS</span><div><strong>RailSeal</strong><small>INSPECTION LAB</small></div></div>
        <span className="environment">FEASIBILITY PROTOTYPE</span>
      </header>
      <section className="hero">
        <p className="eyebrow">FREIGHT SECURITY · COMPUTER VISION</p>
        <h1>Seal inspection,<br /><em>with evidence.</em></h1>
        <p className="intro">Capture a seal image, inspect model availability and route observations for human review. This prototype does not certify authenticity or prove tampering.</p>
      </section>
      <section className="workspace">
        <div className="panel upload">
          <div className="panel-heading"><span>01 / NEW INSPECTION</span><span className="dot" /></div>
          <label className="field-label" htmlFor="seal-image">Seal image</label>
          <input id="seal-image" type="file" accept="image/jpeg,image/png,image/webp" onChange={chooseFile} />
          {file && <p className="file-name">{file.name} · {(file.size / 1024).toFixed(0)} KB</p>}
          <label className="field-label" htmlFor="expected">Expected seal identifier <span>(optional)</span></label>
          <input id="expected" className="text-input" value={expected} onChange={e => setExpected(e.target.value)} placeholder="Enter identifier from authorised manifest" />
          <button disabled={!file || busy} onClick={inspect}>{busy ? "Analysing…" : "Run inspection"}</button>
          <p className="hint">Image is processed by the local API. Persistent evidence storage is not yet enabled.</p>
          {error && <p className="error">{error}</p>}
        </div>
        <div className="panel result">
          <div className="panel-heading"><span>02 / INSPECTION RESULT</span><span className="status">HUMAN REVIEW</span></div>
          {!result ? <div className="empty"><div className="empty-icon">◎</div><strong>Awaiting an inspection</strong><p>Choose an image to see detector and OCR capability results.</p></div> :
            <div className="result-body">
              <div className="metric-grid">
                <div><small>DETECTOR</small><strong>{result.detector_status}</strong></div>
                <div><small>OCR</small><strong>{result.ocr_status}</strong><small className="submetric">{result.ocr_source.replaceAll("_", " ")}</small></div>
              </div>
              <div className="observation"><small>OBSERVED IDENTIFIER</small><strong>{result.observed_identifier ?? "Unavailable"}</strong></div>
              <div className="observation"><small>EXPECTED ID COMPARISON</small><strong>{result.expected_identifier_match === null ? "Not evaluated" : result.expected_identifier_match ? "Match" : "Mismatch — review required"}</strong></div>
              <div className="flags"><small>ADVISORY FLAGS</small>{result.advisory_flags.length ? result.advisory_flags.map(flag => <span key={flag}>{flag.replaceAll("_", " ")}</span>) : <span>No flags returned</span>}</div>
              <p className="disclaimer">{result.disclaimer}</p>
            </div>}
        </div>
      </section>
      <footer>RAILSEAL · INTERNAL FEASIBILITY BUILD · NOT FOR OPERATIONAL RAILWAY DECISIONS</footer>
    </main>
  );
}
