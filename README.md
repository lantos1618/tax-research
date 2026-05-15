# Tax Research

Open, machine-readable research notes on how **56 jurisdictions** tax personal income, capital gains, corporate profits, and crypto — written for **HNW individuals, founders, digital nomads, and crypto-native operators** making cross-border structuring decisions.

Every figure is dated, schema-validated, and cites primary sources. Treat it as a starting point for a conversation with a qualified advisor, not a substitute for one.

> Direction and phased roadmap: [`PLAN.md`](PLAN.md) · Open issues and methodology limits: [`KNOWN_ISSUES.md`](KNOWN_ISSUES.md)

---

## ⚠️ Not tax advice

This repository contains research notes, not professional advice. Tax law changes constantly and the files here may contain errors, outdated rates, or misinterpreted rules.

Before relying on anything here for an actual decision: **consult a qualified tax advisor in the relevant jurisdiction.** The authors accept no liability for losses, penalties, or other consequences from acting on this material. See the [License](#license).

---

## Coverage

**41 countries · 15 sub-national jurisdictions · 56 files in total.**

### Core operating jurisdictions
USA (Federal + California, Delaware, Florida, Nevada, New York, Puerto Rico, South Dakota, Texas, Washington, Wyoming) · Switzerland (Federal + Geneva, Schwyz, Vaud, Zug, Zurich) · UK · Ireland · Isle of Man

### Holding, treasury, and structuring hubs
Liechtenstein · Cayman Islands · Luxembourg · Netherlands · Georgia · Malta · Cyprus

### Crypto and mobility hubs
Thailand · UAE · Singapore · Hong Kong · Estonia · Portugal · El Salvador · Uruguay · Malaysia · Costa Rica

### Offshore reference
BVI · Bermuda · Mauritius · Panama · Andorra · Monaco · Saint Kitts & Nevis · Vanuatu

### Crown Dependencies
Jersey · Guernsey

### G7 / major economies
Canada · France · Germany · Italy · Japan · Spain (full coverage — higher maintenance, see [`PLAN.md`](PLAN.md) Phase 4)

### Other
Australia · Israel · Turkey

### Cross-cutting analyses ([`analyses/`](analyses/))
- **US outbound** — CFC / GILTI / NCTI / BEAT mechanics
- **Swiss outbound** — exit, expatriation, lump-sum
- **Withholding tax treaty matrix** — rates between covered jurisdictions
- **Strategic structuring** — composed scenarios across jurisdictions

Spot-check validation reports live under [`validation/`](validation/).

---

## What's in a file

Every jurisdiction file is a single YAML document with normalised sections. Excerpt from [`jurisdictions/tax_uae.yaml`](jurisdictions/tax_uae.yaml):

```yaml
jurisdiction:
  name: "United Arab Emirates"
  iso: "AE"
  type: "country"
  currency: "AED"
  residency_rule: >
    Three routes to individual tax residency (Cabinet Decision No. 85 of 2022):
    (1) Physical presence of 183+ days in a 12-month period...
  territorial_vs_worldwide: "worldwide"

personal:
  income_tax:    { top_rate: 0, brackets: [], notes: "No personal income tax..." }
  capital_gains_tax: { short_term_rate: 0, long_term_rate: 0, crypto_treatment: "exempt" }
  wealth_tax:    { applies: false }
  exit_tax:      { applies: false }

corporate:
  cit_rate: 9
  free_zone_regimes: [...]      # QFZP, DIFC, ADGM
  pillar_two:    { qdmtt: true, effective_from: "2025-01-01" }

interdependencies:
  - with: "gb"  type: "treaty"  details: "UK-UAE DTA in force..."
  - with: "us"  type: "info-exchange"  details: "FATCA IGA Model 1B..."

meta:
  applicable_tax_year: 2026
  last_verified: "2026-04-19"
  verified_against_sources: ["UAE Federal Tax Authority", "PwC UAE Tax Summary 2026", ...]
  confidence: "high"
```

Full normalised structure is in [`jurisdictions/_template.yaml`](jurisdictions/_template.yaml).

---

## Schema and CI

Every file is validated against [`schema/jurisdiction.schema.json`](schema/jurisdiction.schema.json) by GitHub Actions on every PR ([`.github/workflows/validate.yml`](.github/workflows/validate.yml)).

Required `meta:` fields enforced by the schema:

| Field | Purpose |
|---|---|
| `applicable_tax_year` | e.g. `2026` or `"2026/27"` — which year's law the file reflects |
| `last_verified` | ISO date when figures were cross-checked against primary sources |
| `verified_against_sources` | List of authoritative citations (government, Big-4, primary legislation) |

Files missing these fields **fail CI.** Tax law rots — temporal tagging is non-negotiable.

---

## Repo layout

```
PLAN.md                              # Roadmap, scope, what's in and out
KNOWN_ISSUES.md                      # Resolved issues + methodology limits
jurisdictions/
  _template.yaml                     # Normalised schema (start here for new files)
  tax_<country>.yaml                 # Single-jurisdiction research
  <country>/tax_<country>_<sub>.yaml # Sub-national (US states, Swiss cantons)
analyses/
  analysis_*.yaml                    # Cross-jurisdictional analyses
  YYYY-MM-DD_*.md                    # Dated debate / review documents
validation/
  validation_*.yaml                  # Spot-check validation reports
schema/
  jurisdiction.schema.json           # JSON Schema enforced by CI
scripts/
  validate_jurisdictions.py          # Local validator (run before pushing)
.github/workflows/
  validate.yml                       # CI pipeline
```

---

## Using the data

**Browse:** open any `jurisdictions/tax_<country>.yaml` directly on GitHub — they're readable as plain prose with structured fields.

**Lookup programmatically:**

```python
import yaml

with open("jurisdictions/tax_uae.yaml") as f:
    uae = yaml.safe_load(f)

print(uae["corporate"]["cit_rate"])              # 9
print(uae["personal"]["capital_gains_tax"]["crypto_treatment"])  # "exempt"
print(uae["meta"]["last_verified"])              # "2026-04-19"
```

**Validate locally before pushing:**

```bash
pip install pyyaml jsonschema
python scripts/validate_jurisdictions.py
# OK — 56 jurisdiction files all validate against schema.
```

---

## How this was researched

The bulk of the content was synthesised by an AI assistant from public sources — government tax authority sites, Big-4 country tax guides, OECD documents, primary legislation where accessible — then cross-checked by a second AI pass and primary-source spot-checks.

**Confidence is medium overall.** Individual files carry a self-rated `confidence` field (`low` / `medium` / `high`) reflecting the depth of verification. Even `high` means "the author's second-pass validation didn't surface an error" — it does not mean the file is correct. Treat every figure as needing verification against current primary law before you act on it.

Methodology limits and known gaps: [`KNOWN_ISSUES.md`](KNOWN_ISSUES.md).

---

## Out of scope (deliberately)

- **Volatile protectionist economies** (Argentina, Brazil) — too much churn, low value to the target audience.
- **Indirect tax minutiae** — VAT mechanics, customs, excise are covered only at headline-rate level.
- **Low-relevance US states** — every state with no income tax that isn't FL/TX/WA/NV/SD/WY stays out.
- **Derived / generated files** — no committed `derived/` outputs, no per-topic slices. Generate locally if you want them; canonical form is one YAML per jurisdiction.

See [`PLAN.md`](PLAN.md) for the full reasoning.

---

## Contributing

Corrections welcome. The most useful PRs, in priority order:

1. **Error fixes** — cite the primary source (legislation, official tax authority publication, or court decision). Add a `corrections:` entry under `meta:` documenting what changed and why.
2. **Rate updates** — give the effective date and source. Update `meta.applicable_tax_year` and `meta.last_verified`.
3. **New jurisdictions** — follow [`jurisdictions/_template.yaml`](jurisdictions/_template.yaml). Run `python scripts/validate_jurisdictions.py` before pushing. Start with countries on the [`PLAN.md`](PLAN.md) roadmap.

Please don't add speculation, marketing material, or "structuring strategies." This is a reference, not a tax-planning service.

---

## License

[MIT](LICENSE) — use freely, attribution appreciated, no warranty.

> By using this repository you acknowledge that the content is research notes, not professional advice, and that the authors accept no liability for any consequences of acting on it.
