"""Domain logic for the Haqiqa runnable MVP.

The implementation is intentionally simulation-first and uses only synthetic
data. It is small enough for local tests while preserving the core domain
invariants documented for this repository.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math


PROJECT = json.loads(r'''
{
  "slug": "haqiqa",
  "title": "Haqiqa",
  "tagline": "Provenance-first collaborative OSINT workspace for Arabic-language investigations.",
  "description": "Arabic-first collaborative OSINT evidence, graph analysis, and publishing workbench.",
  "commit": "feat: initialize Haqiqa provenance-first OSINT workbench MVP",
  "ui": "web",
  "banner": "SYNTHETIC PUBLIC-SOURCE EVIDENCE ONLY - HUMAN REVIEW REQUIRED",
  "domain": "lawful provenance-first evidence workbench",
  "endpoints": [
    "POST /v1/investigations",
    "POST /v1/artifacts/import-fixture",
    "POST /v1/artifacts/{id}/extract-entities",
    "POST /v1/entities/{id}/validate",
    "POST /v1/claims",
    "POST /v1/claims/{id}/review",
    "POST /v1/export-packages"
  ],
  "tables": [
    "investigations",
    "workspaces",
    "artifacts",
    "sources",
    "provenance_records",
    "entities",
    "relationships",
    "claims",
    "reviews",
    "redactions",
    "locations",
    "export_packages",
    "audit_events"
  ],
  "roadmap": [
    "Registry-adapter governance framework",
    "Arabic dialect NER evaluation",
    "source archive format",
    "collaborative annotation",
    "public evidence microsite",
    "accessibility and localization review"
  ]
}
''')
SEED = json.loads(r'''
{
  "investigation": "Synthetic procurement and shipping records",
  "artifacts": [
    {
      "id": "art-1",
      "title": "Arabic invoice fixture",
      "text": "شركة النور شحنت حاويات إلى ميناء النهضة في مايو."
    },
    {
      "id": "art-2",
      "title": "English port note",
      "text": "Al Noor Trading scheduled two demo containers through Port Al-Nahda."
    }
  ],
  "entities": [
    {
      "id": "ent-1",
      "label": "شركة النور",
      "type": "organization"
    },
    {
      "id": "ent-2",
      "label": "Port Al-Nahda",
      "type": "location"
    }
  ],
  "claims": [
    {
      "id": "claim-1",
      "status": "draft",
      "confidence": "medium"
    }
  ]
}
''')


def demo_state():
    return copy.deepcopy(SEED)


def summary():
    state = demo_state()
    counts = {key: len(value) for key, value in state.items() if isinstance(value, list)}
    return {
        "project": PROJECT["title"],
        "slug": PROJECT["slug"],
        "tagline": PROJECT["tagline"],
        "banner": PROJECT["banner"],
        "domain": PROJECT["domain"],
        "counts": counts,
        "endpoints": PROJECT["endpoints"],
        "synthetic": True,
    }


def artifact_hash(content):
    if isinstance(content, str):
        content = content.encode("utf-8")
    return hashlib.sha256(content).hexdigest()


def redact_fields(record, fields):
    clean = dict(record)
    for field in fields:
        if field in clean:
            clean[field] = "[REDACTED]"
    return clean


def transition_review(claim, action, reviewer):
    allowed = {("draft", "submit"): "in_review", ("in_review", "approve"): "approved", ("in_review", "reject"): "changes_requested"}
    key = (claim["status"], action)
    if key not in allowed:
        raise ValueError("invalid review transition")
    updated = dict(claim)
    updated["status"] = allowed[key]
    updated.setdefault("reviewers", []).append(reviewer)
    return updated


def export_package(artifacts, claims):
    manifest = {"artifact_hashes": {}, "claims": claims, "redaction_required": True}
    for artifact in artifacts:
        manifest["artifact_hashes"][artifact["id"]] = artifact_hash(artifact["text"])
    manifest["manifest_hash"] = artifact_hash(json.dumps(manifest["artifact_hashes"], sort_keys=True))
    return manifest


def run_demo(payload=None):
    claim = transition_review({"id": "claim-1", "status": "draft"}, "submit", "analyst-a")
    claim = transition_review(claim, "approve", "analyst-b")
    return {"entities": SEED["entities"], "export": export_package(SEED["artifacts"], [claim])}


def handle_endpoint(path, method, payload=None):
    if path in ('/health', '/ready'):
        return {"status": "ok", "project": PROJECT["slug"], "synthetic": True}
    if path in ('/api/v1/summary', '/v1/summary'):
        return summary()
    if path in ('/api/v1/samples', '/v1/samples'):
        return demo_state()
    if path in ('/api/v1/demo/run', '/v1/demo/run'):
        return run_demo(payload or {})
    return {
        "status": "mock-adapter",
        "message": "Endpoint is documented for the MVP contract and returns synthetic demo data.",
        "path": path,
        "method": method,
        "project": PROJECT["slug"],
        "payload": payload or {},
    }
