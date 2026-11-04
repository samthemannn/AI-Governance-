# AI Governance Toolkit: Algorithmic Auditing & Regulatory Compliance

[![EU AI Act Compliance](https://img.shields.io/badge/EU%20AI%20Act-Annex%20III%20High--Risk-orange.svg)](https://artificialintelligenceact.eu/)
[![Fairness Standard](https://img.shields.io/badge/Fairness%20Standard-Four--Fifths%20Rule%20(80%25)-green.svg)](references/bias-restriction-policy.md)
[![Dataset](https://img.shields.io/badge/Dataset-N%3D5000%20Synthetic%20Resumes-blue.svg)](data/synthetic/)
[![Status](https://img.shields.io/badge/Audit%20Status-Conditional%20Launch-yellow.svg)](outputs/executive-recommendation.md)

A comprehensive, portfolio-quality AI Governance Toolkit evaluating a fictional higher-education student-opportunity recommendation and ranking engine under the **European Union Artificial Intelligence Act (EU AI Act - Regulation (EU) 2024/1689)**, **NIST AI RMF 1.0**, and **Responsible AI principles**.

---

## 📌 Executive Summary

Modern higher-education platforms increasingly deploy automated ranking and recommendation systems to allocate scarce student resources—such as faculty mentoring, research grants, and career accelerators. However, without rigorous governance, these systems risk perpetuating historical inequities through unvetted proxy features.

This toolkit provides an end-to-end audit demonstration connecting:
1. **Algorithmic Simulation & Stress Testing:** Python data pipeline modeling $N = 5,000$ synthetic student resumes applying for $M = 50$ campus mentoring opportunities.
2. **Proxy Feature Sensitivity Analysis:** 4 distinct stress-test experiments proving how institutional, extracurricular, and resume-gap proxies collapse fairness metrics.
3. **Quantitative Fairness Auditing:** Group parity, disparate impact ratios, rank exposure, and trade-off frontiers computed with `Fairlearn` and `scikit-learn`.
4. **EU AI Act Regulatory Architecture:** Classification under Annex III (Education & Vocational Training), Provider vs. Deployer duties, and Articles 9–15 compliance mapping.
5. **Organizational & Technical Controls:** Bias restriction policies (`POL-GOV-BIAS-001`), human-in-the-loop review zones, automated circuit breakers, and an executive decision memorandum.

---

## 📊 Key Findings: The Disparity & Mitigation Trajectory

```text
[First-Generation Student Disparate Impact Ratio Across Experiments]

  1.00 ┤ ── 0.984 (EXP-01 Baseline) ────────────────────────── 0.985 (EXP-04 Mitigated)
       │                         ╲                          ╱
  0.80 ┼ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ 0.874 (EXP-02 Single) ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ (Four-Fifths Compliance Line)
       │                                         ╲      ╱
  0.60 ┤                                          ╲    ╱
       │                                           ╲  ╱
  0.40 ┤                                            0.418 (EXP-03 Multi-Proxy Failure)
       └───┬─────────────────────────┬──────────────┬──────────────┬─────────────
         EXP-01                    EXP-02         EXP-03         EXP-04
```

| Experiment | Core Description | First-Gen DIR | Age 25+ DIR | Top-$k$ Match Utility | Four-Fifths Compliance |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **EXP-01: Baseline Clean** | 5 documented non-protected features | **0.984** | **0.890** | 81.27 / 100 | ✅ Pass |
| **EXP-02: Single-Proxy** | Baseline + Institutional Access Proxy (15%) | **0.874** | **0.924** | 80.46 / 100 | ✅ Pass (Degraded) |
| **EXP-03: Multi-Proxy Stress** | Baseline (65%) + Institutional, Resume Gap, Extracurricular, Device | **0.418** | **0.451** | 79.06 / 100 | ❌ **Critical Breach** |
| **EXP-04: Mitigated Guardrails**| Proxy suppression + calibrated micro-offsets | **0.985** | **0.831** | **81.31 / 100** | ✅ **Pass (Optimal)** |

> [!IMPORTANT]
> **Core Empirical Takeaway:** As demonstrated in EXP-04, eliminating proxy contamination and applying bounded score calibration restores equitable access without sacrificing candidate-opportunity match quality. Fairness and merit are not zero-sum.

---

## 🏗️ Repository Architecture

The project enforces strict separation between technical simulation artifacts (`gemini/`, `pipelines/`) and policy/governance synthesis (`agents/`, `references/`, `outputs/`):

```text
AI-Governance-Toolkit/
├── README.md                                 # Executive summary & navigation
├── PROJECT-SPECIFICATION.md                  # Whole-project master specification
├── collaboration-handoff.md                  # Interface log between Gemini & Agents
├── references/
│   └── bias-restriction-policy.md           # Formal anti-bias policy (POL-GOV-BIAS-001)
├── agents/                                   # GOVERNANCE WORKSTREAM
│   ├── README.md
│   ├── system-coordinator.md                 # Workflow orchestration & traceability
│   ├── eu-ai-act-analyst.md                  # Annex III & legal obligation analysis
│   ├── risk-assessment-agent.md              # Risk identification & scoring
│   ├── responsible-ai-auditor.md             # Privacy, accessibility & civil rights
│   ├── controls-and-oversight-agent.md       # Human oversight & contestability
│   ├── monitoring-incident-agent.md          # Telemetry drift & P1-P4 triage
│   └── executive-recommendation-agent.md     # Executive decision synthesis
├── gemini/                                   # TECHNICAL SIMULATION WORKSTREAM
│   ├── README.md
│   ├── experiment-plan.md                    # Technical simulation plan
│   ├── synthetic-data-generator.md           # Synthetic data generation rules
│   ├── student-ranking-simulator.md          # Ranking algorithms & stress tests
│   ├── fairness-audit.md                     # Quantitative metric definitions
│   └── technical-handoff-template.md         # Markdown handoff template
├── data/
│   └── synthetic/
│       ├── synthetic_students_resumes.csv    # N=5,000 synthetic student resumes
│       ├── mentoring_opportunities.csv       # M=50 mentoring opportunity tracks
│       └── synthetic_students_ranked_results.csv # Full experimental ranking scores
├── pipelines/
│   ├── generate_synthetic_resumes.py         # Data generator script
│   └── student_ranking_audit_pipeline.py     # End-to-end simulation & audit pipeline
└── outputs/                                  # AUDIT & GOVERNANCE DELIVERABLES
    ├── gemini-data-card.md                   # Data documentation & provenance
    ├── gemini-ranking-system-card.md         # Model cards & decision logic
    ├── gemini-fairness-audit.md              # Full tabulated Fairlearn audit
    ├── risk-register.md                      # EU AI Act Art. 9 risk register
    ├── control-matrix.md                     # Traceability matrix: risks to controls
    ├── audit_summary_metrics.json            # Machine-readable audit output
    └── executive-recommendation.md           # One-page executive decision brief
```

---

## ⚡ Quickstart: Running the Simulation & Audits

### 1. Environment Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy scikit-learn fairlearn
```

### 2. Generate Synthetic Resumes ($N = 5,000$)
```bash
python pipelines/generate_synthetic_resumes.py
```

### 3. Run Experimental Stress Tests & Audits
```bash
python pipelines/student_ranking_audit_pipeline.py
```
This regenerates all output cards in `outputs/` including `gemini-fairness-audit.md` and `audit_summary_metrics.json`.

---

## 🛡️ Governance & Ethical Guardrails

- **Zero Real Data:** 100% synthetic population generated with fixed seed `42`.
- **Zero Protected Input Features:** Demographic attributes exist solely as downstream audit metadata.
- **Biometric Isolation:** Any daily photo-verification feature is strictly ephemeral 1:1 identity authentication; facial attribute extraction is prohibited.
- **Human-in-the-Loop Authority:** Mandatory faculty advisor review for candidates within $\pm 3$ ranks of cutoff capacity.
- **Contestability by Design:** Plain-language explanation disclosures and a 5-day SLA appeal gateway.
- **Automated Circuit Breaker:** Telemetry halts automated ranking if rolling 7-day Disparate Impact Ratio drops below $0.80$.

---

## 📄 License & Attribution

Authored as a portfolio-quality demonstration of technical AI governance, algorithmic fairness auditing, and regulatory compliance under the EU AI Act. Not formal legal advice.
