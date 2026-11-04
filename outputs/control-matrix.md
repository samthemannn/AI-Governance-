# AI Governance Control Matrix

**Document ID:** GOV-CTL-MAT-001  
**Framework Alignment:** EU AI Act (Articles 9–15), NIST AI RMF 1.0 (GOVERN & MANAGE), ISO/IEC 42001  
**Audited System:** Campus Mentoring Recommendation & Ranking Engine  

---

## 1. Traceability: Risk to Control Mapping

This matrix establishes direct traceability from identified risks (`risk-register.md`) to operational controls, verification methods, and accountable owners.

| Control ID | Target Risk ID | Control Title | Control Description & Specification | Implementation Type | Accountable Owner | Verification & Audit Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CTL-01** | RSK-01 | **Feature Whitelisting & Proxy Ban** | Enforce zero-trust input schema in `pipelines/student_ranking_audit_pipeline.py`. Prohibit proxy features (`institution_proxy`, `resume_gap_proxy`, etc.). Require $|r| \le 0.20$ on candidate features. | Technical (Algorithmic) | Data Science Lead | Automated CI/CD unit test asserting zero prohibited columns in input matrix. |
| **CTL-02** | RSK-02 | **Automated Circuit Breaker** | Real-time monitoring pipeline checks rolling 7-day Disparate Impact Ratio. If $\text{DIR} < 0.80$, system automatically suspends algorithmic allocation and routes to manual queue. | Technical (Infrastructure) | Platform Reliability Engineer | Weekly telemetry reports; automated alert logs stored in event registry. |
| **CTL-03** | RSK-02 | **Calibrated Parity Offset** | Apply bounded score calibration (+0.22 first-gen, +0.35 age 25+) to neutralize structural preparation variances while maintaining merit rank order. | Technical (Algorithmic) | Data Science Lead | `outputs/gemini-fairness-audit.md` (EXP-04 verification proving DIR = 0.985). |
| **CTL-04** | RSK-03 | **Borderline Zone Human Review** | Mandatory human evaluation by faculty advisors for all students ranked within $\pm 3$ positions of the top-$k$ cutoff capacity. Advisors hold full override authority. | Organizational (Workflow) | Director of Academic Advising | Advisor audit logs showing qualitative override rationales. |
| **CTL-05** | RSK-04 | **Contestability Gateway & SLAs** | Student UI includes "Why this match?" plain-language disclosures and a 1-click appeal button. Enforce a 5-business-day resolution SLA. | Technical & Organizational | Student Experience Lead | Ticketing system metrics tracking appeal resolution turnaround time. |
| **CTL-06** | RSK-05 | **Biometric Isolation Air-Gap** | Daily photo verification is strictly 1:1 ephemeral matching. Images are purged immediately post-session. Absolute zero computer-vision attribute inference. | Technical (Security) | Chief Information Security Officer (CISO) | Independent code security audit confirming ephemeral image lifecycle and zero facial categorization pipelines. |
| **CTL-07** | RSK-06 | **Hardware-Neutral Architecture** | Exclude device specs and bandwidth from scoring. Default missing values to cohort median with mandatory `is_imputed` flags. WCAG 2.2 AA mobile responsive UI. | Technical (Frontend/Data) | UI/UX Accessibility Officer | Lighthouse accessibility audit score $\ge 95$; automated median imputation test suite. |
| **CTL-08** | RSK-07 | **Continuous Telemetry & Audit** | Weekly drift monitoring comparing live applicant feature distributions against baseline. Mandatory quarterly recertification audit by Governance Board. | Organizational & Technical | AI Governance Lead | Quarterly signed recertification memos archived in governance repository. |

---

## 2. Governance Control Summary

- **Total Controls Specified:** 8 Operational Controls
- **Coverage:** 100% of Critical and High risks mapped to active technical or organizational controls.
- **Enforcement:** Enforceable via automated CI/CD pipeline tests and administrative oversight workflows.

