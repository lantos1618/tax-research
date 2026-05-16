# Schema

`jurisdiction.schema.json` (JSON Schema draft 2020-12) defines the structure every `jurisdictions/**/*.yaml` should conform to. `_template.yaml` is exempt.

## Validate ad-hoc

```bash
pip install pyyaml jsonschema

python - <<'PY'
import json, sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parent.parent if "__file__" in dir() else Path(".")
schema = json.loads((root / "schema" / "jurisdiction.schema.json").read_text())
validator = Draft202012Validator(schema)

files = sorted(p for p in (root / "jurisdictions").rglob("*.yaml") if p.name != "_template.yaml")
fail = 0
for path in files:
    data = yaml.safe_load(path.read_text())
    errs = sorted(validator.iter_errors(data), key=lambda e: e.path)
    if errs:
        fail += 1
        print(path)
        for e in errs:
            print(f"  - {list(e.absolute_path)}: {e.message}")
print(f"\n{len(files) - fail}/{len(files)} pass")
sys.exit(1 if fail else 0)
PY
```
