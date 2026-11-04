# AI Risk Register: Student Opportunity Ranking Engine

**Document ID:** GOV-REG-RISK-001  
**Framework Alignment:** EU AI Act (Regulation (EU) 2024/1689, Article 9), NIST AI RMF 1.0 (MAP & MEASURE), ISO/IEC 23894  
**Audited System:** Campus Mentoring Recommendation & Ranking Engine  
**Dataset Reference:** $N = 5,000$ synthetic students | $M = 50$ opportunities  

---

## 1. Risk Evaluation Matrix

Risk scores are evaluated on a 1–5 scale: **Risk Score = Likelihood × Impact** (1–25).
- **Critical (20–25):** Immediate system halt.
- **High (12–19):** Substantive mitigation & human oversight required prior to operation.
- **Medium (6–11):** Procedural controls & continuous monitoring required.
- **Low (1–5):** Routine logging.

---

## 2. Comprehensive Risk Register

| Risk ID | Risk Title & Description | Affected Stakeholders | EU AI Act Article | Pre-Mitigation Likelihood | Pre-Mitigation Impact | Pre-Score | Mitigating Controls & Guardrails | Post-Mitigation Likelihood | Post-Mitigation Impact | Residual Score | Risk Status |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| **RSK-01** | **Socioeconomic Proxy Creep:** Unvetted features (e.g. institutional access, off-campus work gaps) unfairly penalize first-generation and non-traditional students. | First-gen students, older learners | Art. 10 (Data Governance) | 5 | 4 | **20 (Critical)** | Strict prohibition of proxy features via `POL-GOV-BIAS-001`; correlation screening ($|r| \le 0.20$). | 1 | 4 | **4 (Low)** | Controlled |
| **RSK-02** | **Disparate Impact in Allocation:** Top-$k$ selections yield a Disparate Impact Ratio below 80% (demonstrated in EXP-03 DIR = 0.418). | Underrepresented student groups | Art. 9, Art. 10 | 5 | 4 | **20 (Critical)** | Calibrated score thresholding; automated circuit breaker auto-pauses engine if rolling 7-day DIR drops below 0.80. | 2 | 3 | **6 (Medium)** | Tolerable / Monitored |
| **RSK-03** | **Automation Bias & Erroneous Reliance:** Academic advisors uncritically accept automated top-$k$ outputs without qualitative evaluation. | Students, Academic advisors | Art. 14 (Human Oversight) | 4 | 4 | **16 (High)** | Mandatory Advisor Training; random sample audits; UI explicitly indicates model confidence and borderline rank zones. | 2 | 2 | **4 (Low)** | Controlled |
| **RSK-04** | **Lack of Contestability & Redress:** Students denied mentorship opportunities have no transparency or avenue to appeal. | Rejected student applicants | Art. 13, Art. 14 | 4 | 3 | **12 (High)** | Plain-language factor explanations ("Why this match?"); automated one-click appeal gateway with 5-day human review SLA. | 1 | 3 | **3 (Low)** | Controlled |
| **RSK-05** | **Biometric Mission Creep:** Daily photo verification feature repurposed to infer demographic attributes, emotional state, or suitability. | All students, Privacy officers | Art. 5 (Prohibited Practices), Art. 10 | 3 | 5 | **15 (High)** | Architectural air-gap: zero model access to images; 1:1 ephemeral verification only; explicit prohibition in `POL-GOV-BIAS-001`. | 1 | 5 | **5 (Low)** | Controlled |
| **RSK-06** | **Digital Divide Penalties:** Students with degraded device hardware or broadband stability experience algorithmic demotion or dropouts. | Rural, low-income students | Art. 10, Art. 15 | 4 | 3 | **12 (High)** | Exclusion of device/network speed indicators from scoring; median imputation with audit tracking; multi-device mobile optimization. | 1 | 2 | **2 (Low)** | Controlled |
| **RSK-07** | **Data Drift & Degradation:** Post-launch shift in student applicant demographics leads to unmonitored model degradation. | University administration | Art. 15, Art. 72 | 4 | 3 | **12 (High)** | Weekly automated telemetry; drift monitors for feature distributions; mandatory quarterly governance re-certification. | 2 | 2 | **4 (Low)** | Controlled |

---

## 3. Residual Risk Summary & Sign-off

- **Pre-Mitigation Profile:** 2 Critical Risks, 5 High Risks (Unacceptable for launch).
- **Post-Mitigation Profile:** 0 Critical, 0 High, 2 Medium, 5 Low Risks.
- **Governance Sign-off:** Conditional approval recommended subject to the implementation of the controls outlined in `control-matrix.md`.

