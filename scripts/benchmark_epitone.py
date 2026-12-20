#!/usr/bin/env python3
"""Capture Epitone Burmese output as an isolated diagnostic, never as gold.

The benchmark deliberately does not normalize away or score provider output.
Install the exact pinned wheel in a disposable environment before running.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import platform
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FIXTURE = ROOT / "tests" / "fixtures" / "goruut-probes.txt"
EPITONE_WHEEL_SHA256 = (
    "371f5633855664173b4349cf2495318827a6883769645b25a49d1c1ea656b965"
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_probes(path: Path) -> list[str]:
    """Read fixture lines without altering Burmese text or punctuation."""
    return [
        line.rstrip("\r\n")
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def unconverted_myanmar_codepoints(value: str) -> list[str]:
    """Return residual Myanmar letters/marks, excluding preserved punctuation and digits."""
    found = []
    for char in value:
        name = unicodedata.name(char, "")
        category = unicodedata.category(char)
        if name.startswith("MYANMAR ") and category not in {"Po", "Nd", "Zs"}:
            codepoint = f"U+{ord(char):04X}"
            if codepoint not in found:
                found.append(codepoint)
    return found


def capture_outputs(inputs: list[str], g2p: Any) -> list[dict[str, Any]]:
    """Preserve each raw result or its isolated failure."""
    outputs = []
    tokenized = getattr(g2p, "transliterate_tokenized", None)
    for text in inputs:
        try:
            raw = g2p.transliterate(text)
            if not isinstance(raw, str):
                raise TypeError("Epitone transliterate() did not return a string.")
            tokens = tokenized(text) if callable(tokenized) else None
            residual = unconverted_myanmar_codepoints(raw)
            outputs.append({
                "status": "PARTIAL" if residual else "OK",
                "raw_output": raw,
                "nfd": unicodedata.normalize("NFD", raw),
                "nfc": unicodedata.normalize("NFC", raw),
                "tokens": tokens,
                "tokens_scope": "SYLLABLE_PHONE_TOKENS_NO_TEXT_SPANS",
                "unconverted_myanmar": residual,
                "error_type": None,
            })
        except Exception as exc:  # keep one provider failure from hiding other probes
            outputs.append({
                "status": "ERROR",
                "raw_output": None,
                "nfd": None,
                "nfc": None,
                "tokens": None,
                "tokens_scope": "SYLLABLE_PHONE_TOKENS_NO_TEXT_SPANS",
                "unconverted_myanmar": [],
                "error_type": type(exc).__name__,
            })
    return outputs


def build_report(
    inputs: list[str],
    outputs: list[dict[str, Any]],
    *,
    engine_version: str,
    fixture_sha256: str,
    harness_sha256: str,
) -> dict[str, Any]:
    """Build an inspectable raw-output report with no accuracy inference."""
    if len(inputs) != len(outputs):
        raise ValueError("There must be exactly one output per input.")
    for output in outputs:
        if not isinstance(output, dict) or output.get("status") not in {"OK", "PARTIAL", "ERROR"}:
            raise ValueError("Each output must be a typed OK, PARTIAL or ERROR record.")

    return {
        "schema_version": "1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "engine": "epitone",
        "engine_version": engine_version,
        "input_count": len(inputs),
        "returned_output_count": sum(item["status"] in {"OK", "PARTIAL"} for item in outputs),
        "complete_output_count": sum(item["status"] == "OK" for item in outputs),
        "partial_output_count": sum(item["status"] == "PARTIAL" for item in outputs),
        "error_count": sum(item["status"] == "ERROR" for item in outputs),
        "provenance": {
            "engine": "epitone",
            "engine_version": engine_version,
            "wheel_sha256": EPITONE_WHEEL_SHA256,
            "fixture_sha256": fixture_sha256,
            "harness_sha256": harness_sha256,
            "python_version": platform.python_version(),
            "python_implementation": platform.python_implementation(),
            "platform": platform.platform(),
        },
        "eligible_verified_gold_count": 0,
        "exact_match_count": None,
        "exact_match_accuracy": None,
        "accuracy_status": "NOT_ASSESSED_NO_INDEPENDENT_GOLD",
        "note": (
            "Raw Epitone output only. These structural probes are not pronunciation gold. "
            "Provider output, including tone and phonation, is not independently validated. "
            "PARTIAL marks output retaining Myanmar letters or combining signs; punctuation and digits may pass through."
        ),
        "records": [
            {"input": text, **output}
            for text, output in zip(inputs, outputs, strict=True)
        ],
    }


def write_report(path: Path, report: dict[str, Any]) -> str:
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(rendered, encoding="utf-8")
    digest = sha256_file(path)
    path.with_suffix(path.suffix + ".sha256").write_text(digest + "\n", encoding="ascii")
    return digest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    try:
        from epitone import BurmeseG2P
    except ImportError:
        parser.error(
            "Epitone is optional and is not a project dependency. "
            "Install the pinned wheel in a disposable environment."
        )

    try:
        version = importlib.metadata.version("epitone")
    except importlib.metadata.PackageNotFoundError:
        version = "unknown"
    if version != "0.1.0":
        parser.error(f"Expected pinned Epitone 0.1.0, found {version}.")

    inputs = load_probes(args.fixture)
    engine = BurmeseG2P(include_tones=True, include_phonation=True)
    outputs = capture_outputs(inputs, engine)
    report = build_report(
        inputs,
        outputs,
        engine_version=version,
        fixture_sha256=sha256_file(args.fixture),
        harness_sha256=sha256_file(Path(__file__).resolve()),
    )
    if args.output:
        digest = write_report(args.output, report)
        print(f"Epitone raw-output report: {args.output}")
        print(f"Report SHA-256: {digest}")
        print(
            f"Returned: {report['returned_output_count']}/{report['input_count']}; "
            f"complete: {report['complete_output_count']}; partial: {report['partial_output_count']}; "
            f"errors: {report['error_count']}; gold: 0; accuracy: NOT_ASSESSED"
        )
    else:
        sys.stdout.write(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return 0 if report["error_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
