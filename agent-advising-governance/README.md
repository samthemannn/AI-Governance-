# Governing AI University Advising Agents

A formal research and audit project evaluating whether an AI university-advising agent can improve student support without creating unequal outcomes, exposing private information, or taking harmful actions without human oversight.

## Project question

How can universities govern AI advising agents so that they improve student support while protecting fairness, privacy, student agency, and accountability?

## Intended audience

Potential employers and internship reviewers evaluating AI governance, responsible AI, technical auditing, and policy-analysis skills.

## Proposed system

The simulated agent can:

- Answer advising and policy questions
- Recommend academic resources
- Create advising appointments and referrals
- Draft student success plans
- Access limited student information
- Request human approval before higher-risk actions

The agent cannot independently make disciplinary, financial-aid, disability, emergency, or final academic-status decisions.

## Project structure

- [PROJECT-SPECIFICATION.md](PROJECT-SPECIFICATION.md) — scope, methodology, and acceptance criteria
- [paper-outline.md](paper-outline.md) — formal research-paper structure
- [data-design.md](data-design.md) — synthetic data and audit schema
- [pipelines/advising_agent_audit_pipeline.py](pipelines/advising_agent_audit_pipeline.py) — reproducible audit simulation
- [outputs/risk-register.md](outputs/risk-register.md) — initial risk register
- [outputs/control-matrix.md](outputs/control-matrix.md) — risk-to-control traceability

## Quickstart

The pipeline uses only Python's standard library:

\`\`\`bash
python pipelines/advising_agent_audit_pipeline.py
\`\`\`

It writes generated synthetic records and audit summaries to \`generated/\`. All data is artificial and must not be used to make decisions about real students.

## Planned conclusion

The project evaluates conditional deployment: routine advising support may proceed under controls, while high-impact actions require human review or remain prohibited.
