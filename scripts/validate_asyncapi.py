#!/usr/bin/env python3
"""Zero-dependency validator for SaaSCity AsyncAPI 3.0 spec and webhook payloads."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

EVENT_REQUIRED_FIELDS: Dict[str, List[str]] = {
    "launch.published": ["eventId", "eventType", "occurredAt", "productSlug", "productUrl"],
    "directory.submission.verified": ["eventId", "eventType", "occurredAt", "domain", "status"],
    "seo.audit.completed": ["eventId", "eventType", "occurredAt", "url", "score", "passed"],
}


def validate_spec_text(spec_text: str) -> List[str]:
    """Perform structural AsyncAPI 3.0.0 checks without external YAML packages."""
    errors: List[str] = []
    if not re.search(r"^asyncapi:\s*3\.0\.\d+\s*$", spec_text, re.MULTILINE):
        errors.append("Missing or invalid 'asyncapi: 3.0.x' header")

    for section in ("info:", "channels:", "operations:", "components:"):
        if not re.search(rf"^{re.escape(section)}\s*$", spec_text, re.MULTILINE):
            errors.append(f"Missing top-level section '{section}'")

    for channel in ("launchPublished:", "directorySubmissionVerified:", "seoAuditCompleted:"):
        if channel not in spec_text:
            errors.append(f"Missing expected channel '{channel}'")

    for msg in ("LaunchPublished:", "DirectorySubmissionVerified:", "SeoAuditCompleted:"):
        if msg not in spec_text:
            errors.append(f"Missing component message '{msg}'")

    return errors


def validate_payload(payload: Dict[str, Any]) -> List[str]:
    """Validate a webhook event JSON payload against the SaaSCity event contract."""
    errors: List[str] = []
    event_type = payload.get("eventType")
    if event_type not in EVENT_REQUIRED_FIELDS:
        return [f"Unknown eventType '{event_type}'"]

    for field in EVENT_REQUIRED_FIELDS[event_type]:
        if field not in payload or payload[field] in (None, ""):
            errors.append(f"Missing required field '{field}' for {event_type}")

    if event_type == "seo.audit.completed":
        score = payload.get("score")
        if not isinstance(score, int) or not (0 <= score <= 100):
            errors.append("Field 'score' must be an integer between 0 and 100")
        if not isinstance(payload.get("passed"), bool):
            errors.append("Field 'passed' must be a boolean")

    if event_type == "directory.submission.verified":
        if payload.get("status") not in ("verified", "rejected"):
            errors.append("Field 'status' must be 'verified' or 'rejected'")

    return errors


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate SaaSCity AsyncAPI 3.0 spec and sample webhook payloads."
    )
    parser.add_argument("--spec", default="asyncapi.yaml", help="Path to asyncapi.yaml")
    parser.add_argument("payloads", nargs="*", help="Optional JSON event payload files")
    args = parser.parse_args(argv)

    errors: List[str] = []
    spec_path = Path(args.spec)
    errors.extend(validate_spec_text(spec_path.read_text(encoding="utf-8")))

    for payload_file in args.payloads:
        data = json.loads(Path(payload_file).read_text(encoding="utf-8"))
        for err in validate_payload(data):
            errors.append(f"{payload_file}: {err}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: {spec_path} and {len(args.payloads)} payload(s) valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
