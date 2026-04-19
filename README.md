# Tax Research

Open-source jurisdictional tax research for fintech, crypto, and cross-border entities. Covers personal income tax, corporate tax, capital gains, withholding, holding regimes, crypto-specific treatment, treaty networks, CFC rules, Pillar Two exposure, and substance requirements across 31 jurisdictions.

## ⚠️ Not Tax Advice

**This repository contains research notes, not professional advice.** Tax law changes constantly, and the files here may contain errors, outdated rates, or misinterpreted rules. See [`KNOWN_ISSUES.md`](KNOWN_ISSUES.md) for a list of issues identified during validation that have not yet been corrected.

Before relying on anything here for an actual decision: **consult a qualified tax advisor in the relevant jurisdiction**. The authors accept no liability for losses, penalties, or other consequences from acting on this material.

## Coverage

**31 jurisdictions** organised by tier:

- **Tier 1 (core operating jurisdictions):** USA (Federal, Wyoming, Delaware, Puerto Rico), Switzerland (Federal, Zug, Zurich), Isle of Man, UK, Ireland
- **Tier 2 (holding / treasury / structuring):** Liechtenstein, Cayman Islands, Luxembourg, Georgia
- **Tier 3 (alternatives):** USA (Nevada, Texas, South Dakota), Switzerland (Schwyz), BVI, Singapore, UAE, Estonia, Netherlands, Malta, Portugal, Hong Kong
- **Tier 4 (additional research):** Australia, Cyprus, Jersey, Guernsey, Bermuda, Mauritius, Panama, Andorra, Monaco

Plus cross-cutting analyses:
- US outbound (CFC / GILTI / NCTI / BEAT)
- Swiss outbound
- Withholding tax treaty matrix
- Strategic structuring scenarios
- Per-region validation reports

## Schema

Every jurisdiction file follows [`tax_template.yaml`](tax_template.yaml). The template covers:

- **Personal:** income tax, CGT, wealth tax, inheritance, gift, social security, exit tax
- **Corporate:** CIT, IP box, holding regime, VAT/GST, payroll, withholding, DST, transfer pricing
- **Structures:** trusts, foundations, LLC equivalents
- **International:** treaty count, CRS/FATCA status, CFC rules, PE definition, substance
- **Crypto:** legal status, mining/staking/DeFi/NFT taxation, reporting, travel rule
- **Oddities:** jurisdiction-specific quirks with strategic relevance

## Repo layout

```
plan.yaml                       # Research priorities, tier classification, known issues
tax_template.yaml               # Normalized schema all jurisdiction files follow
tax_<country>.yaml              # Single-jurisdiction research files
<country>/tax_<country>_<sub>.yaml  # Sub-national (states, cantons, territories)
analysis_*.yaml                 # Cross-jurisdictional analyses
validation_*.yaml               # Spot-check validation reports
KNOWN_ISSUES.md                 # Errors identified but not yet corrected
```

## How this was researched

The bulk of the content was synthesised by an AI assistant from public sources (government sites, Big-4 country tax guides, OECD documents, primary legislation where accessible) and then partially validated through a second AI pass that identified factual errors. **Confidence is medium overall.** Treat every figure as needing verification against current primary law.

## Contributing

Corrections welcome. The most useful PRs are:

1. **Error fixes** with citation to the primary source (legislation, official tax authority publication).
2. **Rate updates** with effective date and source.
3. **New jurisdictions** following [`tax_template.yaml`](tax_template.yaml).

Please don't add speculation, marketing material, or "structuring strategies." This is a reference, not a tax-planning service.

## License

[MIT](LICENSE) — use freely, attribution appreciated, no warranty.
