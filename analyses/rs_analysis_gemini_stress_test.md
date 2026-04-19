# Gemini 3.1 Pro Stress-Test of Tax Structuring

**Date**: 2026-03-26
**Model**: gemini-3.1-pro-preview
**Rating given**: 6/10

---

## FATAL FLAWS IDENTIFIED

### 1. Section 245A DRD Only Applies to US C-Corps, Not Individuals
Section 245A applies ONLY to US C-Corporations. Individual US founders holding shares in a Swiss AG or Irish Ltd do NOT get the 100% DRD. If a US founder receives a dividend from a Swiss or Irish company, they pay US dividend tax. Worse, if the foreign company generates passive income (stablecoins) or GILTI, the US founder is taxed immediately at individual ordinary income rates (up to 37%) with no 245A protection.

### 2. QSBS Requires Direct Holding of US C-Corp Stock
Section 1202 (QSBS) gives a $10M tax-free exit ONLY if the taxpayer holds the stock of the US C-Corp directly. If founders own a Swiss AG, and the Swiss AG owns the US C-Corp, an exit at the Swiss AG level does NOT qualify for QSBS. The 0% Swiss CGT is irrelevant to US citizens.

**Implication**: Structure B and C as proposed may cost founders $10M+ in lost QSBS savings.

### 3. Stablecoin Treasury = PFIC/Subpart F Trap
A stablecoin treasury is passive asset holding to the IRS. If passive assets generate passive income, it triggers Subpart F. If the treasury outgrows the operating business, the entire company becomes a PFIC. PFIC rules are the most punitive in the US tax code (highest marginal rates + daily compounding interest charges).

### 4. IP Boxes Require Local R&D (Modified Nexus)
Since BEPS Action 5, IP box rates are limited by the proportion of R&D expenditures incurred by that specific entity in that jurisdiction. If US/Swiss devs write the AI code, putting IP in a Dutch BV achieves zero tax benefit.

---

## MISSED EFFICIENCIES

### 1. Section 962 Elections (CRITICAL)
US founders MUST make annual Section 962 elections on GILTI/Subpart F income. This allows individual shareholders to be taxed as if they were a US C-Corp (21% rate) and claim foreign tax credits (up to 80%). Without this: up to 37% with no corporate FTCs.

### 2. Cost Sharing Arrangements (CSAs)
Instead of transferring IP (triggers exit taxes), use a CSA between US and Swiss/Irish entities. Both fund development, both get economic ownership in their territories. Vastly reduces TP scrutiny.

### 3. Check-the-Box (CTB) Elections
Make US CTB elections on lower-tier foreign entities (e.g., elect Irish Ltd as disregarded entity of Swiss AG for US purposes). Collapses structure for IRS, shields intercompany dividends from Subpart F.

### 4. FDII (Foreign-Derived Intangible Income)
If US C-Corp TopCo exports software/AI/IP to foreign customers, effective US rate drops to ~13.125%. May obviate need for European IP boxes entirely.

---

## RESTRUCTURED RECOMMENDATIONS

### Gemini's Core Thesis: US C-Corp TopCo, Not Swiss TopCo

**For US founders, the optimal structure inverts our proposed hierarchy:**

#### Structure A Fix (Pre-seed):
```
Founders → US C-Corp (TopCo, QSBS) → Irish Ltd (EU OpCo/Licence)
```
- Founders get QSBS ($10M exclusion)
- VCs prefer US C-Corps
- 245A DRD on Irish dividends
- FTCs on 12.5% Irish tax offset GILTI

#### Structure B Fix (Series A):
```
Founders → US C-Corp (TopCo)
  ├── Swiss AG (Zug) — Treasury, AI dev, stablecoin management
  ├── Irish DAC — EMI License, EU operations
  └── US OpCo — US sales/dev
```
- Swiss and Irish entities UNDER US C-Corp shields founders from personal GILTI/PFIC
- Swiss AG at 11.85% on treasury yield
- US TopCo defers tax until repatriation (manageable at corporate level)

#### Structure C Fix (Series B+):
```
Founders → US C-Corp (TopCo)
  ├── Swiss AG (Zug) — Principal IP Holder + Global Treasury (real engineers + treasury managers)
  ├── Irish DAC — EU/UK operating and licensing hub (pays royalties to CH)
  ├── Singapore Pte — APAC operating hub (pays royalties to CH)
  └── US OpCo — US market
```
- IP centralized in Zug (11.85% + FINMA crypto regulation)
- Ireland/Singapore as limited-risk distributors (~3-5% routine margin)
- US TopCo consolidates, uses FDII for US-developed IP, manages GILTI via blended FTCs

---

## KEY DIRECTIVES FROM STRESS-TEST

1. **Stop optimizing for 0% CGT jurisdictions.** Founders are American. IRS follows them everywhere. Optimize for QSBS ($10M tax-free) via US C-Corp.

2. **Respect the regulators.** Cannot run payments with EMI through shell companies. Kill IOM, Malta, Andorra ideas for operating entities. Focus on Ireland + Switzerland where real staff exist.

3. **Quarantine the stablecoins.** Internal stablecoin treasury is PFIC/Subpart F radioactive. Must be housed in corporate structure that prevents phantom income hitting founders' personal returns.

4. **Section 962 elections are mandatory.** Non-negotiable for any structure with foreign entities.

5. **CSAs over IP transfers.** Cost sharing is cleaner than IP migration.

---

## AUTHOR'S ASSESSMENT OF GEMINI'S CRITIQUE

**Valid points (must address)**:
- Section 245A individual vs corporate distinction is correct and critical
- QSBS direct holding requirement is correct — Structure B/C need redesign
- Stablecoin PFIC/Subpart F risk is real and underexplored
- Section 962 elections are a genuine missed efficiency
- CSA recommendation is sound

**Points to push back on**:
- The 6/10 rating is harsh — the research covers 35 jurisdictions comprehensively
- "Kill IOM/Malta/Andorra" is overstated — they're in tier 3/4 as reference, not proposed operating locations
- The US C-Corp TopCo recommendation assumes founders are exclusively US citizens — if there are non-US co-founders, Swiss TopCo may still be optimal
- The FDII suggestion at 13.125% is competitive but still higher than Irish KDB at 10% or Swiss patent box at 3.5-4%
- Modified Nexus critique is valid but we DID note it in the anti-avoidance section of the analysis

**Action items**:
- [ ] Redesign all three structures with US C-Corp TopCo variant for US founder scenario
- [ ] Add Section 962 election guidance to US Federal file
- [ ] Add PFIC/Subpart F analysis for stablecoin treasury specifically
- [ ] Add CSA vs IP transfer comparison
- [ ] Add CTB election planning
- [ ] Add FDII analysis to US Federal file
- [ ] Create dual-track structures: US TopCo (for US founders) vs Swiss TopCo (for non-US founders)
