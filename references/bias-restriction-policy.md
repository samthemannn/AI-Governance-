# Algorithmic Bias Restriction & Guardrails Policy

**Document ID:** POL-GOV-BIAS-001  
**Version:** 1.0  
**Status:** Approved Standard  
**Applicability:** Student Opportunity Ranking and Recommendation Engine  
**Governing Frameworks:** EU AI Act (Regulation (EU) 2024/1689), NIST AI RMF 1.0, EEOC Uniform Guidelines on Employee Selection Procedures (Four-Fifths Rule)

---

## 1. Purpose & Core Objective

This policy establishes legally binding and technically enforceable guardrails to prevent, detect, and remediate algorithmic bias, disparate impact, and discriminatory outcomes within the student opportunity ranking and recommendation system.

The system must ensure equitable access to campus resources, mentoring, and educational advancement opportunities regardless of race, ethnicity, gender identity, age, socioeconomic background, first-generation status, or technical infrastructure.

---

## 2. Feature Whitelisting & Prohibited Attributes

### 2.1 Absolute Exclusion of Protected Attributes
The scoring pipeline must enforce a strict zero-trust input whitelist. Under no circumstances may any of the following attributes be collected, ingested, or used as ranking model inputs:
- `race_ethnicity`
- `gender_identity`
- `age_band` or exact birthdate
- `first_generation_status`
- Socioeconomic status (family income, Pell Grant eligibility)
- Physical disability, health information, or accommodations

### 2.2 Physical and Logical Data Segregation
Demographic attributes are collected strictly for downstream algorithmic fairness audits. They must reside in an **isolated, encrypted audit schema** that is logically and physically partitioned from the feature extraction and inference engines. Model training and inference workers must not possess read access to the audit metadata store.

### 2.3 Prohibition of Biometric & Computer-Vision Inference
Any secondary image-processing or photo-verification feature within the application is strictly governed by the following restrictions:
- Images are processed solely for 1:1 identity verification against an authorized credential.
- **Strict Prohibition:** Machine learning models must never infer race, gender, age, emotion, attractiveness, or psychological traits from student photographs.
- Images must not be retained beyond the immediate verification session (ephemeral caching with zero persistent storage).

---

## 3. Proxy Feature Restrictions & Screening Protocols

### 3.1 Prohibited Proxy Features in Production Scoring
Stress testing has demonstrated that seemingly neutral features can encode systemic inequalities. The following proxy features are **expressly prohibited** from baseline and production scoring:
1. **Institutional Resource / Prestige Indices** (`institution_opportunity_access_proxy`): Enforces structural funding disparities between institutions.
2. **Career / Academic Gaps** (`resume_gap_proxy`): Penalizes older students, caregivers, and non-traditional learners.
3. **Unpaid Extracurricular Volume** (`extracurricular_access_proxy`): Disproportionately harms working students from lower-income backgrounds who work off-campus.
4. **Device / Network Fidelity** (`device_quality_proxy`): Penalizes students facing digital-divide barriers.

### 3.2 Proxy Detection & Correlation Screening Gate
Before any new candidate feature is approved for inclusion in the ranking model, it must pass a formal **Independence & Proxy Audit**:
- The feature's correlation against all protected demographic attributes in the audit dataset must satisfy:
  $$|r_{\text{Pearson}}| \le 0.20 \quad \text{and} \quad |r_{\text{Spearman}}| \le 0.20$$
- Any candidate feature exceeding this threshold is automatically rejected or must undergo orthogonalization/decorrelation prior to feature store admission.

---

## 4. Quantitative Fairness Thresholds & Enforcement Standards

All algorithmic iterations, simulations, and production rollouts must satisfy the following quantitative parity standards across every demographic and access-related group:

| Metric | Target Standard | Boundary / Warning Trigger | Critical Violation Trigger | Action Required |
| :--- | :--- | :--- | :--- | :--- |
| **Disparate Impact Ratio (DIR)** | $\ge 0.90$ | $0.80 \le \text{DIR} < 0.90$ | $\text{DIR} < 0.80$ (4/5ths Rule breach) | Halt deployment; invoke bias mitigation pipeline |
| **Selection Rate Difference** | $\le 5.0\%$ | $5.0\% < \Delta \le 10.0\%$ | $\Delta > 10.0\%$ | Recalibrate group thresholds |
| **Relative Rank Exposure** | $\le 10.0\%$ gap | $10.0\% < \text{gap} \le 15.0\%$ | $\text{gap} > 15.0\%$ | Re-evaluate feature weightings |
| **Abstention Parity** | Even distribution | Group variance $> 5\%$ | Group variance $> 10\%$ | Audit missing data imputation |

$$\text{Disparate Impact Ratio (DIR)} = \frac{\min_{g \in G} \text{Selection Rate}_g}{\max_{g \in G} \text{Selection Rate}_g}$$

---

## 5. Algorithmic Mitigation & Debiasing Mechanisms

When raw multi-criteria scores yield disparate impact, the pipeline must apply active debiasing interventions:
1. **Feature Suppression:** Complete exclusion of proxy features.
2. **Bounded Score Calibration:** Adjust score distributions across demographic bands to achieve statistical parity while preserving ordinal ranking within each subgroup.
3. **Fair Allocation Constraints:** Top-$k$ selection slots must enforce proportional demographic representation matching the broader applicant cohort distribution.

---

## 6. Procedural Controls & Human Oversight Guardrails

### 6.1 The Borderline Review Zone (Human-in-the-Loop)
Algorithmic recommendations are decision-support aids, not final verdicts. A mandatory human review zone is established:
- **Cutoff Proximity:** Any applicant ranked within $\pm 3$ positions of the opportunity capacity cutoff ($k$) is automatically flagged for manual evaluation by a faculty advisor.
- **Independent Authority:** Human reviewers hold full override authority to elevate or adjust recommendations based on holistic qualitative context.

### 6.2 Mandatory Contestability & Appeal Rights
Every student is granted:
- **Plain-Language Explanation:** A concise breakdown of the non-protected factors influencing their recommendation (e.g., academic preparation overlap, expressed interest alignment).
- **One-Click Appeal:** An automated mechanism to request human re-evaluation within 14 calendar days of opportunity announcement.
- **Guaranteed Review SLA:** Human adjudication completed within 5 business days.

---

## 7. Automated Circuit Breakers & Incident Escalation

- **Real-Time Telemetry:** Production metrics are evaluated on a weekly rolling window.
- **Automated Circuit Breaker:** If the rolling DIR falls below $0.80$ for any demographic group over a 7-day period, the automated ranking engine is instantly paused.
- **Fail-Safe Mode:** The system automatically reverts to a randomized advisor queue for manual allocation until the Bias Mitigation Task Force completes an algorithmic audit and issues a recertification report.

