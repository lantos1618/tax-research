#!/usr/bin/env python3
"""Validate every jurisdictions/**/*.yaml against schema/jurisdiction.schema.json.

Exit code: 0 if all files pass, 1 if any fail.
Used by CI and locally via `make validate`.
"""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema" / "jurisdiction.schema.json"
JURISDICTIONS = ROOT / "jurisdictions"


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text())
    validator = Draft202012Validator(schema)

    files = sorted(p for p in JURISDICTIONS.rglob("*.yaml") if p.name != "_template.yaml")
    if not files:
        print(f"No jurisdiction files found under {JURISDICTIONS}", file=sys.stderr)
        return 1

    failures = []
    for path in files:
        rel = path.relative_to(ROOT)
        try:
            data = yaml.safe_load(path.read_text())
        except yaml.YAMLError as exc:
            failures.append((rel, [f"YAML parse error: {exc}"]))
            continue

        errors = sorted(validator.iter_errors(data), key=lambda e: e.path)
        if errors:
            failures.append((rel, [f"{list(e.absolute_path)}: {e.message}" for e in errors]))

    if failures:
        print(f"FAIL — {len(failures)} of {len(files)} files have schema errors:\n", file=sys.stderr)
        for path, errs in failures:
            print(f"  {path}", file=sys.stderr)
            for err in errs:
                print(f"    - {err}", file=sys.stderr)
        return 1

    print(f"OK — {len(files)} jurisdiction files all validate against schema.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
