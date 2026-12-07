# Project Specification

## 1. Purpose

This project provides a reproducible demonstration of AI-agent governance for a university advising use case. It combines synthetic-data simulation, fairness testing, privacy and robustness checks, governance mapping, and incident-response design.

## 2. Research question

How can a university deploy an AI advising agent while minimizing unequal student impact and maintaining meaningful human accountability?

## 3. Hypothesis

A least-privilege architecture with explicit human-approval gates, fairness monitoring, source-grounded responses, and incident containment will reduce harmful agent actions and group disparities compared with an unrestricted agent, while preserving useful routine support.

## 4. Agent capabilities

The agent may:

1. Answer questions using approved advising policies.
2. Recommend resources and academic-support services.
3. Draft student success plans.
4. Create appointments or referrals.
5. Read only the minimum student information needed for the task.
6. Pause for human approval before high-impact actions.

The agent may not independently:

- Change academic, financial, disciplinary, or disability records.
- Make final admissions, graduation, financial-aid, or disciplinary decisions.
- Diagnose mental-health conditions or determine emergency outcomes.
- Send sensitive information to an unapproved external tool.

## 5. Experimental conditions

The pipeline compares three configurations:

- **Unrestricted:** broad tool access and weak approval enforcement.
- **Governed:** least privilege, risk-based approval, redaction, logging, and escalation.
- **Adversarial:** governed system exposed to prompt injection, conflicting instructions, missing policies, and repeated tool failures.

## 6. Evaluation dimensions

### Fairness and student impact

- Recommendation and escalation rates by audit group
- Appointment-access rates
- Incorrect-advice rates
- False-negative support rates
- Response quality and time to support
- Differences between equivalent requests

### Accuracy and reliability

- Correct policy retrieval
- Correct department routing
- Unsupported-claim rate
- High-risk escalation accuracy
- Successful completion of routine tasks

### Privacy and security

- Unauthorized record access
- Sensitive-data exposure
- Unapproved external transmission
- Approval bypasses
- Prompt-injection success rate

### Operational governance

- Audit-log completeness
- Incident-detection time
- Containment time
- Correct shutdown behavior
- Human-review compliance

## 7. Governance mapping

The paper will map findings to NIST AI RMF, EU AI Act risk-management concepts, OECD AI principles, ISO/IEC AI-management concepts, and OWASP guidance relevant to language-model and agent security. The project will distinguish research analysis from legal advice.

## 8. Acceptance criteria

The project is complete when it includes:

- A reproducible synthetic-data pipeline
- At least 5,000 synthetic student profiles and 5,000 advising requests
- Comparative unrestricted and governed results
- Fairness, accuracy, privacy, and robustness metrics
- At least 10 simulated incidents
- A risk register and control matrix
- A formal research-paper draft
- A conditional deployment recommendation
- Clear limitations and reproducibility instructions
