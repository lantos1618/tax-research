# Roadmap

This file captures the direction of the repo after a structured debate with Gemini 3.1 Pro on 2026-04-19. Original Gemini critique is in `analyses/2026-04-19_gemini_repo_direction.md`.

## North Star

**Audience:** HNW individuals, founders, digital nomads, and crypto-native operators making cross-border structuring decisions. Not multinational tax departments, not US W-2 employees, not academics.

**Implication:** prioritize jurisdictions this audience actually moves money/people to. De-prioritize G7 behemoths whose tax codes we can't realistically maintain in a YAML file and whose readers are better served by Big-4 country guides.

## In scope

- **Crypto-friendly + offshore + low-tax** jurisdictions (current core)
- **High-mobility hubs** the audience actually relocates to (Thailand, Dubai, Lisbon, Tbilisi, San Salvador, etc.)
- **US states with sourcing relevance** (FL, TX, CA, NY, WA) — without these, US Federal alone is incomplete for personal structuring
- **Cross-border interdependencies** (treaty matrices, CFC interactions)

## Out of scope

- **G7 behemoths in detail** — Germany, France, Japan, Italy: stub-only files with exit-tax pointers and a note "consult a local Big-4 country guide for current rates." Maintaining the full tax code in YAML is unrealistic.
- **Volatile protectionist economies** — Argentina, Brazil: too much churn, low value to target audience.
- **Indirect tax minutiae** — VAT mechanics, customs, excise: covered only at headline-rate level.
- **State-level minutiae for low-relevance states** — every US state with no income tax that isn't FL/TX/WA stays out.

## Phased plan

### Phase 1 — Structural foundation (this PR)
1. Reorg flat root into `jurisdictions/`, `analyses/`, `validation/` subdirs
2. Add temporal metadata to template: `applicable_tax_year`, `last_verified`, `verified_against_sources`
3. Backfill temporal metadata in all 35 existing files
4. GitHub Actions: JSON Schema validation on PR
5. Update README to reflect scope/direction
6. Add Thailand as the highest-priority new jurisdiction (proof of new conventions)

### Phase 2 — High-mobility hubs (next batch)
7. **El Salvador** — Bitcoin Law, zero-tax tech regime
8. **Uruguay** — 10-year HNW tax holiday
9. **Malaysia** — Labuan IBFC, MM2H visa, recent territorial tightening
10. **Costa Rica** — territorial system, retiree visa

### Phase 3 — US states (sourcing essentials)
11. **Florida** — no state income tax, retiree/HNW magnet
12. **Texas** *(already exists, expand for personal tax sourcing rules)*
13. **California** — punitive sourcing, exit-tax-like rules
14. **New York** — statutory residency, 183-day trap
15. **Washington** — capital gains tax (new), no income tax

### Phase 4 — Stub G7 (out-of-scope, but pointer files)
16. **Germany**, **France**, **Japan**, **Italy**, **Spain** — stub files (~2KB each) with: headline rates, exit-tax flag, "see Big-4 country guide" pointer. No deep maintenance promised.

### Phase 5 — Niche reference (Tier 4)
17. **Israel** — startup-hub, 10-year new-resident exemption
18. **Saint Kitts & Nevis**, **Vanuatu** — citizenship-by-investment + zero income tax
19. **Turkey** — 23% CIT, recent Pillar Two adoption

### Phase 6 — Additional Swiss cantons (low priority)
20. **Geneva**, **Vaud** — for non-Zug-friendly cantonal contrast

## What's deliberately not on this list (and why)

- **Argentina, Brazil** — too volatile, hyper-complex, low audience overlap
- **South Korea, India** — large markets but tax codes change too fast for a YAML repo to track usefully
- **Mexico** — interesting but not a primary HNW destination for our audience
- **Czech Republic, Hungary** — keep on watch list, no commitment yet
- **South Africa** — exit tax is interesting; defer to v2

## Conventions going forward

- **One file per jurisdiction.** Monolithic YAML is the canonical form. No derived files committed (no `derived/` folder, no per-topic generated files). If readers need a topic slice, they can run a script.
- **CI-enforced schema.** All jurisdiction files must validate against `tax_template.yaml`'s JSON Schema. No exceptions.
- **Every file ships with `applicable_tax_year` and `last_verified`.** A file without these dates fails CI.
- **Folder structure:** `jurisdictions/<country>.yaml` (or `jurisdictions/<country>/` for sub-jurisdictions like USA, Switzerland). `analyses/` for cross-cutting work. `validation/` for spot-check reports.
- **Stub files are first-class.** A 2KB G7 stub with "see external guide" is better than a 30KB file we can't keep current.

## Out of scope: derived/computed files

Gemini's specific warning, which we accept: **do not commit auto-generated derived files** alongside canonical YAMLs. It pollutes git history and creates merge conflicts. If we ever want machine-readable topic slices (`crypto.yaml`, `cit_rates.csv`), generate them from a `make` target locally and don't commit the output.
