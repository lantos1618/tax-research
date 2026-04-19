# Gemini 3.1 Pro adversarial review — repo direction

**Date:** 2026-04-19
**Model:** gemini-3.1-pro-preview, role: adversarial
**Reviewing:** proposed jurisdiction additions and file-structure options
**Outcome:** redirected the roadmap (see `PLAN.md`)

---

## 1. What's over-confident or wrong

**Your jurisdiction prioritization is fundamentally misaligned with your repo's DNA.**
You are prioritizing G7 behemoths (Germany, France, Japan) out of a misplaced sense of "embarrassment." Look at your existing list: BVI, Cayman, UAE, Swiss cantons, Malta, Cyprus. Your repo is clearly built for HNW individuals, digital nomads, crypto wealth, and offshore structuring. G7 tax codes are massive, highly volatile, and require native expertise to maintain. Adding Germany will bloat your repo with rules that your target audience only cares about for *exit tax* purposes. You will burn out trying to keep the French tax code updated in a YAML file.

**Option C is a version-control trap.**
Committing derived files (`derived/by_topic/crypto.yaml`) alongside canonical files will destroy your PR review process. If a contributor updates the crypto rate in `tax_germany.yaml`, the PR will also include automated diffs in `crypto.yaml`, `cit_rates.csv`, and `all_rates.json`. This pollutes the git history and creates merge conflicts when multiple people edit different countries simultaneously.

## 2. What's missing

**High-impact mobility jurisdictions.**
You missed the actual jurisdictions your demographic is moving to right now:

- **Thailand:** Critical gap. They completely overhauled their foreign-sourced income tax rules in 2024.
- **El Salvador:** Zero-tax tech regime and Bitcoin law. Mandatory for a repo tracking crypto.
- **Malaysia:** Labuan entity structuring and recent territorial tax tightening.
- **Uruguay:** The premier South American tax residency for HNWs (10-year tax holiday), vastly more relevant than your proposed Argentina or Brazil.

**Temporal tagging (Tax Years).**
Tax law rots. A UAE file from 2022 is actively dangerous today due to the 2023 Corporate Tax introduction. Your `tax_template.yaml` lacks mandatory `effective_date`, `applicable_tax_year`, and `last_verified` fields.

**Root directory organization.**
Your root folder is a junk drawer. Mixing `tax_andorra.yaml`, `analysis_us_outbound.yaml`, and `.gitignore` in the same flat directory is amateurish.

## 3. What you will regret

**Building extraction scripts without strict CI schema validation.**
If you write Python scripts to parse these YAMLs (your Option C plan) without implementing strict JSON/YAML Schema validation via GitHub Actions, you will regret it immediately. Open-source contributors will use `crypto_tax:` instead of `crypto_rate:`, or add a string where a float is expected, and your scripts will break daily. Other open-source legal/tax repos (like those built around OpenFisca) survive entirely because of rigid, CI-enforced schemas.

**Adding volatile, protectionist economies for "education."**
You will regret adding Argentina and Brazil (Tier B/C). Their tax codes are hyper-complex, highly protectionist, and change with every political wind. They offer zero value for cross-border structuring and will become stale the moment you merge the PR.

**Delaying US States.**
You will regret leaving FL, TX, CA, NY, and WA in Tier D. US Federal tax analysis is practically useless for personal structuring without the state layer. Sourcing rules for NY vs. FL are the entire ballgame for US-connected individuals.

## 4. One-line recommendation

> Move all `tax_*.yaml` into a `jurisdictions/` folder, stick to Option A (Monolithic) enforced by strict CI schema validation, and prioritize high-mobility hubs (Thailand, El Salvador, US States) over unmaintainable G7 behemoths.

---

## What we accepted

- Folder reorganisation into `jurisdictions/`, `analyses/`, `validation/` ✓
- Option A (monolithic per-jurisdiction) with strict CI schema ✓
- Temporal metadata fields (`applicable_tax_year`, `last_verified`) ✓
- Thailand, El Salvador, Uruguay, Malaysia added to high-priority queue ✓
- US states promoted to Phase 3 ✓
- Argentina, Brazil dropped from roadmap ✓
- G7 demoted to "stub-only" status ✓

## What we partially modified

- Costa Rica added (Gemini didn't propose, but fits the "high-mobility" thesis)
- G7 not entirely cut: Phase 4 keeps tiny pointer stubs since "no Germany at all" looks like an obvious gap to first-time visitors. Stub files are explicitly opt-out of deep maintenance.

## What we rejected

None — Gemini's critique was strong on every point.
