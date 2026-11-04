# Collaboration Handoff Record

**Document:** `collaboration-handoff.md`  
**Status:** Completed & Ready for Review  
**Version:** 1.0  
**Technical Collaborator:** Gemini Simulation Workstream (`gemini/`, `pipelines/`)  
**Governance & Synthesis:** Governance Agent Workstream (`agents/`, `references/`, `outputs/`)  

---

## 1. Division of Labor & Deliverable Traceability

| Workstream Component | Primary Owner | Deliverable File | Verification Status |
| :--- | :--- | :--- | :---: |
| **Synthetic Student Population** | Gemini | `data/synthetic/synthetic_students_resumes.csv` ($N=5,000$) | ✅ Verified |
| **Mentoring Opportunity Portfolio** | Gemini | `data/synthetic/mentoring_opportunities.csv` ($M=50$) | ✅ Verified |
| **Data Architecture & Provenance** | Gemini | `outputs/gemini-data-card.md` | ✅ Delivered |
| **Ranking System Formulation** | Gemini | `outputs/gemini-ranking-system-card.md` | ✅ Delivered |
| **Experimental Auditing (4 Runs)** | Gemini | `outputs/gemini-fairness-audit.md` | ✅ Delivered |
| **Anti-Bias Policy & Guardrails** | Governance | `references/bias-restriction-policy.md` | ✅ Delivered |
| **EU AI Act & Risk Assessment** | Governance | `outputs/risk-register.md` | ✅ Delivered |
| **Controls & Human Oversight** | Governance | `outputs/control-matrix.md` | ✅ Delivered |
| **Executive Decision Memo** | Governance | `outputs/executive-recommendation.md` | ✅ Delivered |

---

## 2. Technical Handoff Summary (From Gemini to Governance)

- **Dataset Summary:** $N = 5,000$ synthetic student resumes, $M = 50$ opportunity tracks. Fully reproducible with fixed seed `42`.
- **Key Experimental Findings:**
  - **EXP-01 (Baseline Clean):** First-Gen DIR = **0.984**, Age Band DIR = **0.890**, Utility = **81.27**. Parity and utility are strong under clean multi-criteria scoring.
  - **EXP-02 (Single-Proxy):** Adding 15% institutional resource access proxy reduces First-Gen DIR to **0.874**.
  - **EXP-03 (Multi-Proxy Stress Test):** Incorporating institutional, resume gap, extracurricular, and device proxies causes severe disparate impact: First-Gen DIR collapses to **0.418** (4/5ths rule critical breach), and Age 25+ DIR drops to **0.451**. Utility drops to **79.06**.
  - **EXP-04 (Mitigated Guardrails):** Complete proxy suppression + calibrated micro-offset restores First-Gen DIR to **0.985** and Age DIR to **0.831** while achieving peak utility (**81.31**).
- **Technical Limitations Disclosed:**
  - Synthetic data distributions do not represent specific real-world universities.
  - Subgroups with small sample sizes (`Non-binary/Other`, $N=175$) exhibit wider statistical variance requiring human advisor oversight rather than pure algorithmic gating.

---

## 3. Governance Synthesis Summary (From Governance to Stakeholders)

- **EU AI Act Determination:** High-Risk Annex III, Point 3(a)/(b) (Education and Vocational Training) applies if opportunity allocation impacts student educational trajectory or career access. Articles 9–15 mandatory obligations are mapped in `outputs/control-matrix.md`.
- **Human Oversight Implementation:** Mandatory human review zone established for candidates within $\pm 3$ ranks of cutoff capacity. Advisors retain full unilateral override authority.
- **Incident Protocol:** Automated circuit breaker pauses scoring if rolling 7-day DIR drops below 0.80.
- **Final Disposition:** **CONDITIONAL LAUNCH** approved with five mandatory technical and operational prerequisites.
