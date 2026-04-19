# Known Issues

Tracks errors identified during validation. PRs welcome.

## Resolved (verified 2026-04-19)

All previously listed issues have been addressed in the source files. Each fix is documented in a `corrections:` block in the relevant file's `meta:` section, with primary-source verification.

| Issue | File | Status |
|---|---|---|
| US-Singapore "treaty" referenced as in force | `analysis_us_outbound.yaml` | Fixed — no comprehensive income tax treaty exists; only 1983 shipping/aircraft agreement and FATCA IGA |
| US-Georgia treaty status misstated | `analysis_us_outbound.yaml` | Fixed — clarified as USSR/CIS successor treaty (1973/1994), not modern bilateral |
| NCTI effective rate ~14% (was wrong) | `analysis_us_outbound.yaml`, `analysis_structuring.yaml` | Fixed — corrected to ~12.6% post-OBBBA (40% Section 250 deduction × 21%) |
| US-Malta interest/royalty WHT shown as 0% | `analysis_us_outbound.yaml` | Fixed — corrected to 10% (treaty Articles 11, 12) |
| Zurich cantonal multiplier 98% for 2026 | `switzerland/tax_switzerland_zurich.yaml` | Fixed — 95% for 2026-2027 per Cantonal Council vote (3-percentage-point cut) |
| Swiss ALV solidarity contribution status | `switzerland/tax_switzerland_federal.yaml` | Fixed 2026-04-19 — entire 1% surcharge above CHF 148,200 abolished 1 Jan 2023 (verified against admin.ch) |
| IoM personal allowance not 2026/27 figure | `tax_iom.yaml` | Fixed — £17,000 (single) / £34,000 (jointly assessed) per 2026/27 Budget |
| Estonia defense tax described as in force | `tax_estonia.yaml` | Fixed — abolished by Parliament 19 Jun 2025 before taking effect; replaced by permanent VAT/income tax rises to 24% |
| Netherlands Box 3 threshold | `tax_netherlands.yaml` | Fixed — €59,357 per individual / €118,714 per fiscal partner couple for 2026 (Belastingdienst confirmed) |
| UK IHT NRB freeze end date | `uk/tax_uk.yaml` | Fixed — frozen until April 2031 (Autumn Budget 2025 extension from 2030) |
| PR Social Security wage base + Act 60 cutoff | `usa/tax_usa_puerto_rico.yaml` | Fixed — $184,500 (2026); Act 60 Ch.2 0% rate applies to decrees pre-2027, 4% for post-2026 decrees |

## Open issues

None at present. If you find one, please open an issue or PR.

## Methodology limitations

- **Confidence levels are author-assigned**, not externally audited. A "HIGH" confidence rating means the author's second-pass validation didn't surface an error — it does not mean the file is correct.
- **Sources are not consistently cited** at the field level. Most files cite primary legislation in the `meta.sources` block, but individual rates are not always footnoted.
- **The crypto sections** are particularly volatile — many jurisdictions are mid-transition (MiCA implementation, CARF rollout, Pillar Two interactions). Verify against current guidance.
- **Pillar Two coverage** is summarised at the headline level. Implementation details (QDMTT vs IIR vs UTPR ordering, transitional safe harbours) vary by jurisdiction and are not exhaustively captured.
- **Tax rates and thresholds change annually.** All files were last comprehensively reviewed on the dates shown in their `meta.last_updated` field. Verify against current primary law before relying on any figure.
