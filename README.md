# Tax Research

Open-source jurisdictional tax research focused on **HNW individuals, founders, digital nomads, and crypto-native operators** making cross-border structuring decisions. 32 jurisdictions covered (and growing). Direction and scope are documented in [`PLAN.md`](PLAN.md).

## ⚠️ Not Tax Advice

**This repository contains research notes, not professional advice.** Tax law changes constantly, and the files here may contain errors, outdated rates, or misinterpreted rules. See [`KNOWN_ISSUES.md`](KNOWN_ISSUES.md) for the open-issue tracker.

Before relying on anything here for an actual decision: **consult a qualified tax advisor in the relevant jurisdiction**. The authors accept no liability for losses, penalties, or other consequences from acting on this material.

## Coverage

**32 jurisdictions** organised by tier (see [`PLAN.md`](PLAN.md) for direction):

- **Core operating jurisdictions:** USA (Federal, Wyoming, Delaware, Puerto Rico, Nevada, Texas, South Dakota), Switzerland (Federal, Zug, Zurich, Schwyz), Isle of Man, UK, Ireland
- **Holding / treasury / structuring:** Liechtenstein, Cayman Islands, Luxembourg, Georgia, Netherlands
- **Crypto / mobility hubs:** Thailand, UAE, Singapore, Hong Kong, Estonia, Portugal, Malta
- **Offshore reference:** BVI, Bermuda, Mauritius, Panama, Andorra, Monaco
- **Crown Dependencies:** Jersey, Guernsey
- **Other:** Australia, Cyprus

Cross-cutting analyses live under [`analyses/`](analyses/):
- US outbound (CFC / GILTI / NCTI / BEAT)
- Swiss outbound
- Withholding tax treaty matrix
- Strategic structuring scenarios

Per-region validation reports live under [`validation/`](validation/).

## Schema and conventions

Every jurisdiction file follows [`jurisdictions/_template.yaml`](jurisdictions/_template.yaml) and is validated against [`schema/jurisdiction.schema.json`](schema/jurisdiction.schema.json) by GitHub Actions on every PR.

Required `meta:` fields:
- **`applicable_tax_year`** — e.g. `2026` or `"2026/27"`
- **`last_verified`** — ISO date when figures were cross-checked against primary sources
- **`verified_against_sources`** — list of authoritative citations consulted

Files without these fields fail CI. Tax law rots — temporal tagging is non-negotiable.

## Repo layout

```
PLAN.md                              # Roadmap and scope
KNOWN_ISSUES.md                      # Open issue tracker
jurisdictions/
  _template.yaml                     # Normalized schema (start here for new files)
  tax_<country>.yaml                 # Single-jurisdiction research
  <country>/tax_<country>_<sub>.yaml # Sub-national (states, cantons)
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

## Local development

```bash
# Validate all jurisdiction files against schema
pip install pyyaml jsonschema
python scripts/validate_jurisdictions.py
```

## How this was researched

The bulk of the content was synthesised by an AI assistant from public sources (government sites, Big-4 country tax guides, OECD documents, primary legislation where accessible) and then validated via a second AI pass and primary-source spot-checks. **Confidence is medium overall.** Treat every figure as needing verification against current primary law.

## Out of scope

This repo deliberately does **not** attempt to comprehensively cover G7 behemoths in detail (Germany, France, Japan, Italy). Their tax codes are too complex and volatile to maintain in YAML. For those jurisdictions, consult a Big-4 country tax guide. We may add stub files with exit-tax pointers for completeness — see [`PLAN.md`](PLAN.md).

We also avoid hyper-volatile protectionist regimes (Argentina, Brazil) that change with every political cycle.

## Contributing

Corrections welcome. The most useful PRs are:

1. **Error fixes** with citation to the primary source (legislation, official tax authority publication).
2. **Rate updates** with effective date and source. Update `meta.applicable_tax_year` and `meta.last_verified`.
3. **New jurisdictions** following [`jurisdictions/_template.yaml`](jurisdictions/_template.yaml). Run `python scripts/validate_jurisdictions.py` before pushing.

Please don't add speculation, marketing material, or "structuring strategies." This is a reference, not a tax-planning service.

## License

[MIT](LICENSE) — use freely, attribution appreciated, no warranty.
