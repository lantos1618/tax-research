# Known Issues

Errors identified during validation but not yet corrected in the source files. PRs welcome.

## Critical

- **`analysis_us_outbound.yaml`** — References a US-Singapore tax treaty that **does not exist**. Any analysis depending on US-SG treaty rates is wrong.
- **`analysis_us_outbound.yaml`** — References a US-Georgia tax treaty as in-force; the treaty was **denied** and is not effective.

## High

- **`analysis_us_outbound.yaml`** — NCTI (formerly GILTI) effective rate stated as ~14%; correct figure post-OBBBA is ~12.6% (40% Section 250 deduction). Directionally correct but specific rate is wrong throughout the file.
- **`analysis_us_outbound.yaml`** — US-Malta interest and royalty WHT shown as 0%; correct rate is 10% under the current treaty.
- **`analysis_structuring.yaml`** — Inherits the NCTI ~14% error from the US outbound analysis.

## Medium

- **`switzerland/tax_switzerland_zurich.yaml`** — Cantonal multiplier shown as 98% for 2026; correct value is 95%.
- **`switzerland/tax_switzerland_federal.yaml`** — ALV solidarity contribution incorrectly described as abolished; only the temporary debt-relief surcharge was removed.
- **`tax_iom.yaml`** — Personal allowance figure does not reflect 2026/27 increase to £17k.
- **`tax_estonia.yaml`** — Defense tax described as in force; it was abolished and never took effect. This error is pervasive in the file.
- **`tax_netherlands.yaml`** — Box 3 threshold needs 2026 update.
- **`uk/tax_uk.yaml`** — IHT NRB freeze described as extending to 2030; correct date is 2031.
- **`usa/tax_usa_puerto_rico.yaml`** — Social Security wage base uses 2024 figure; needs update. Act 60 Chapter 2 CGT cutoff date is ambiguous and needs clarification.

## Methodology limitations

- **Confidence levels are author-assigned**, not externally audited. A "HIGH" confidence rating means the author's second-pass validation didn't surface an error — it does not mean the file is correct.
- **Sources are not consistently cited** at the field level. Most files cite primary legislation in the `meta.sources` block, but individual rates are not always footnoted.
- **The crypto sections** are particularly volatile — many jurisdictions are mid-transition (MiCA implementation, CARF rollout, Pillar Two interactions). Verify against current guidance.
- **Pillar Two coverage** is summarised at the headline level. Implementation details (QDMTT vs IIR vs UTPR ordering, transitional safe harbours) vary by jurisdiction and are not exhaustively captured.

If you find additional issues, please open an issue or PR.
