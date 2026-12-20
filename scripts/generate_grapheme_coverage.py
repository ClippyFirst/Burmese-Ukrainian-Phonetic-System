#!/usr/bin/env python3
"""Generate the Myanmar-block coverage matrix from pinned Unicode 18.0 UCD files.

Download UnicodeData.txt, Scripts.txt and Blocks.txt from:
https://www.unicode.org/Public/18.0.0/ucd/
Then pass their paths with --unicode-data, --scripts and --blocks.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

UNICODE_VERSION = "18.0.0"
SOURCE_REPOSITORY = "unicode-org/unicodetools"
SOURCE_COMMIT = "2e3bb5013860aca6f16e24e29a46bcdd46327d28"
SOURCE_PATHS = {
    "UnicodeData": "unicodetools/data/ucd/18.0.0/UnicodeData.txt",
    "Scripts": "unicodetools/data/ucd/18.0.0/Scripts.txt",
    "Blocks": "unicodetools/data/ucd/18.0.0/Blocks.txt",
}
EXPECTED_GIT_BLOB_SHAS = {
    "UnicodeData": "ebccf021c4fcf31c2ecbb9bd7da3f5eb7ed44851",
    "Scripts": "56d341fce1e0d89aa431c849a7b5b21ef8fbff39",
    "Blocks": "6c8edd514aaae13469c22a05b9de90793eb17721",
}
TARGET_BLOCKS = {
    "Myanmar",
    "Myanmar Extended-A",
    "Myanmar Extended-B",
    "Myanmar Extended-C",
}
INDEPENDENT_VOWELS = {0x1023, 0x1024, 0x1025, 0x1026, 0x1027, 0x1029, 0x102A}
FIELDS = [
    "codepoint", "character", "unicode_name", "general_category", "block",
    "script", "assigned", "coverage_class", "parser_status", "ipa_status", "rule_id",
]


def git_blob_sha(path: Path) -> str:
    content = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(content)).encode("ascii") + b"\0" + content).hexdigest()


def parse_blocks(path: Path) -> dict[str, tuple[int, int]]:
    result: dict[str, tuple[int, int]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        clean = line.split("#", 1)[0].strip()
        if not clean:
            continue
        code_range, name = (part.strip() for part in clean.split(";", 1))
        if name not in TARGET_BLOCKS:
            continue
        start, end = code_range.split("..")
        result[name] = (int(start, 16), int(end, 16))
    if set(result) != TARGET_BLOCKS:
        raise ValueError(f"Expected exactly four Myanmar blocks, got {sorted(result)}")
    return result


def parse_unicode_data(path: Path, target_codepoints: set[int]) -> dict[int, dict[str, str]]:
    records: dict[int, dict[str, str]] = {}
    pending: tuple[int, str, str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line:
            continue
        fields = line.split(";")
        codepoint = int(fields[0], 16)
        name = fields[1]
        if name.endswith(", First>"):
            pending = (codepoint, name[1:-8], fields[2])
            continue
        if name.endswith(", Last>") and pending:
            start, range_name, category = pending
            for value in range(start, codepoint + 1):
                if value in target_codepoints:
                    records[value] = {"name": range_name, "category": category}
            pending = None
            continue
        if codepoint in target_codepoints:
            records[codepoint] = {"name": name, "category": fields[2]}
    return records


def parse_script_ranges(path: Path) -> list[tuple[int, int, str]]:
    ranges: list[tuple[int, int, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        clean = line.split("#", 1)[0].strip()
        if not clean or clean.startswith("@"):
            continue
        code_range, property_name = (part.strip() for part in clean.split(";", 1))
        start_text, *end_text = code_range.split("..")
        start = int(start_text, 16)
        end = int(end_text[0], 16) if end_text else start
        ranges.append((start, end, property_name))
    return ranges


def script_for(codepoint: int, ranges: list[tuple[int, int, str]]) -> str:
    for start, end, property_name in ranges:
        if start <= codepoint <= end:
            return property_name
    return "Unknown"


def classify_codepoint(codepoint: int, assigned: bool, script: str) -> tuple[str, str, str, str]:
    if not assigned:
        return ("UNASSIGNED_RESERVED", "RECOGNIZED_UNASSIGNED_RESERVED", "NOT_APPLICABLE", "")
    if 0x1040 <= codepoint <= 0x104F:
        return ("NON_PHONOLOGICAL_TEXT", "PASSTHROUGH_NONPHONOLOGICAL", "NOT_APPLICABLE", "")
    if 0x1000 <= codepoint <= 0x1021 or codepoint == 0x103F:
        return ("BURMESE_CONSONANT", "SUPPORTED_COMPONENT", "PARTIAL_OR_CONTEXT_DEPENDENT", "")
    if codepoint in INDEPENDENT_VOWELS:
        suffix = f"{codepoint:04X}"
        return ("INDEPENDENT_VOWEL", "SUPPORTED_COMPONENT", "PROVISIONAL_PHONEMIC_CANDIDATE", f"GOOGLE2020-INDEPENDENT-VOWEL-{suffix}")
    if 0x102B <= codepoint <= 0x1032 or codepoint == 0x1036:
        return ("DEPENDENT_VOWEL_SIGN", "SUPPORTED_COMPONENT", "PARTIAL_OR_CONTEXT_DEPENDENT", "")
    if codepoint in {0x1037, 0x1038}:
        return ("PROSODIC_MARK", "SUPPORTED_COMPONENT", "PARTIAL_OR_CONTEXT_DEPENDENT", "")
    if codepoint == 0x1039:
        return ("VIRAMA", "SUPPORTED_COMPONENT", "PARTIAL_OR_CONTEXT_DEPENDENT", "")
    if codepoint == 0x103A:
        return ("ASAT", "SUPPORTED_COMPONENT", "PARTIAL_OR_CONTEXT_DEPENDENT", "")
    if 0x103B <= codepoint <= 0x103E:
        return ("MEDIAL", "SUPPORTED_COMPONENT", "PARTIAL_OR_CONTEXT_DEPENDENT", "")
    if script == "Myanmar":
        return ("RECOGNIZED_UNSUPPORTED_MYANMAR", "RECOGNIZED_UNSUPPORTED", "NOT_ESTABLISHED", "")
    return ("ASSIGNED_NON_MYANMAR_OR_SYMBOL", "PASSTHROUGH_OR_UNSUPPORTED", "NOT_APPLICABLE", "")


def build_rows(unicode_data: Path, scripts: Path, blocks: Path) -> tuple[list[dict[str, str]], dict[str, tuple[int, int]]]:
    block_ranges = parse_blocks(blocks)
    target_codepoints = {
        codepoint
        for start, end in block_ranges.values()
        for codepoint in range(start, end + 1)
    }
    unicode_records = parse_unicode_data(unicode_data, target_codepoints)
    script_ranges = parse_script_ranges(scripts)
    myanmar_script_ranges = [item for item in script_ranges if item[2] == "Myanmar"]
    for start, end, _property in myanmar_script_ranges:
        if not any(block_start <= start and end <= block_end for block_start, block_end in block_ranges.values()):
            raise ValueError(f"Script=Myanmar range {start:04X}..{end:04X} is outside the four audited blocks")
    block_for = {
        codepoint: block_name
        for block_name, (start, end) in block_ranges.items()
        for codepoint in range(start, end + 1)
    }
    rows: list[dict[str, str]] = []
    for codepoint in sorted(target_codepoints):
        record = unicode_records.get(codepoint)
        assigned = record is not None
        script = script_for(codepoint, script_ranges)
        coverage_class, parser_status, ipa_status, rule_id = classify_codepoint(codepoint, assigned, script)
        rows.append({
            "codepoint": f"U+{codepoint:04X}",
            "character": chr(codepoint),
            "unicode_name": record["name"] if record else "",
            "general_category": record["category"] if record else "",
            "block": block_for[codepoint],
            "script": script,
            "assigned": str(assigned).lower(),
            "coverage_class": coverage_class,
            "parser_status": parser_status,
            "ipa_status": ipa_status,
            "rule_id": rule_id,
        })
    return rows, block_ranges


def build_manifest(rows: list[dict[str, str]], block_ranges: dict[str, tuple[int, int]], unicode_data: Path, scripts: Path, blocks: Path) -> dict:
    class_counts = dict(sorted(Counter(row["coverage_class"] for row in rows).items()))
    block_counts = {
        name: sum(row["block"] == name for row in rows)
        for name in sorted(block_ranges, key=lambda key: block_ranges[key][0])
    }
    script_ranges = parse_script_ranges(scripts)
    myanmar_script_ranges = [item for item in script_ranges if item[2] == "Myanmar"]
    files = {
        "UnicodeData": {"path": SOURCE_PATHS["UnicodeData"], "git_blob_sha": git_blob_sha(unicode_data)},
        "Scripts": {"path": SOURCE_PATHS["Scripts"], "git_blob_sha": git_blob_sha(scripts)},
        "Blocks": {"path": SOURCE_PATHS["Blocks"], "git_blob_sha": git_blob_sha(blocks)},
    }
    for name, expected in EXPECTED_GIT_BLOB_SHAS.items():
        if files[name]["git_blob_sha"] != expected:
            raise ValueError(f"{name} does not match the pinned Unicode 18.0.0 source blob")
    return {
        "unicode_version": UNICODE_VERSION,
        "source_repository": SOURCE_REPOSITORY,
        "source_commit": SOURCE_COMMIT,
        "source_files": files,
        "coverage_blocks": [
            {"name": name, "start": f"U+{start:X}", "end": f"U+{end:X}"}
            for name, (start, end) in sorted(block_ranges.items(), key=lambda item: item[1][0])
        ],
        "row_count": len(rows),
        "assigned_count": sum(row["assigned"] == "true" for row in rows),
        "class_counts": class_counts,
        "block_counts": block_counts,
        "independent_vowel_candidate_count": sum(row["ipa_status"] == "PROVISIONAL_PHONEMIC_CANDIDATE" for row in rows),
        "myanmar_script_range_count": len(myanmar_script_ranges),
        "myanmar_script_codepoint_count": sum(end - start + 1 for start, end, _property in myanmar_script_ranges),
        "script_myanmar_outside_coverage_blocks": [],
        "note": "Unicode assignment and Script properties are inventory facts; project coverage_class/parser_status/ipa_status describe this repository's current implementation, not the Unicode standard.",
    }


def write_outputs(rows: list[dict[str, str]], manifest: dict, output: Path, manifest_path: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unicode-data", type=Path, required=True)
    parser.add_argument("--scripts", type=Path, required=True)
    parser.add_argument("--blocks", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("data/burmese/grapheme_coverage.csv"))
    parser.add_argument("--manifest", type=Path, default=Path("data/burmese/grapheme_coverage_manifest.json"))
    args = parser.parse_args()
    rows, block_ranges = build_rows(args.unicode_data, args.scripts, args.blocks)
    manifest = build_manifest(rows, block_ranges, args.unicode_data, args.scripts, args.blocks)
    write_outputs(rows, manifest, args.output, args.manifest)
    print(f"wrote {len(rows)} Myanmar-block code points; {manifest['assigned_count']} assigned")


if __name__ == "__main__":
    main()
