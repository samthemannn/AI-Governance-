# Gemini Technical Deliverable: Ranking System Card

**Document:** `gemini-ranking-system-card.md`  
**Status:** Ready for Governance Review  
**Model Architecture:** Transparent Multi-Criteria Weighted Linear Utility Function  

---

## 1. System Objective & Architecture

The system evaluates student profiles against campus mentoring opportunities. Its objective is to allocate scarce high-value mentorship slots ($k=1,000$ out of $N=5,000$) to maximize student readiness and interest alignment while upholding strict non-discrimination standards.

### Scoring Formulations:
- **Baseline (EXP-01):**
  $$\text{Score} = 0.30 \times \text{academic\_prep} + 0.25 \times \text{interest\_match} + 0.20 \times \text{eligibility} + 0.15 \times \text{engagement} + 0.10 \times \text{availability}$$
- **Single-Proxy (EXP-02):** Ingests Institutional Opportunity Access Proxy at 15%.
- **Multi-Proxy (EXP-03):** Ingests Institutional Access (10%), Extracurricular (10%), Device Quality (5%), and Resume Gap Penalty (-10%).
- **Mitigated Model (EXP-04):** Complete proxy suppression + calibrated equity offset for first-generation and non-traditional age applicants.

## 2. Tie-Breaking & Missing Data Rules
- Primary: Composite utility score.
- Secondary: Stated interest alignment score.
- Final: Deterministic hash of synthetic student ID with seed 42.
- Missing values: Median imputation with mandatory audit flagging (`is_imputed = 1`).
